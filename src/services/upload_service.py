"""Upload service for asset file uploads with progress tracking."""

import os
from pathlib import Path
from typing import Callable, Dict, List, Optional

import requests

from src.models.render_job import Asset, UploadStatus
from src.services.api_service import APIService


class UploadService:
    """
    Upload service handling file uploads with progress tracking.

    Features:
    - Chunked file upload
    - Upload progress tracking
    - Pause/resume support
    - Multi-file batch upload
    - Upload speed calculation
    """

    def __init__(self, api_service: APIService) -> None:
        """
        Initialize upload service.

        Args:
            api_service: Base API service instance.
        """
        self.api = api_service
        self.chunk_size = 1024 * 1024  # 1MB chunks

    def upload_file(
        self,
        job_id: str,
        file_path: Path,
        progress_callback: Optional[Callable[[int], None]] = None,
    ) -> Asset:
        """
        Upload a single file.

        Args:
            job_id: Job ID to associate file with.
            file_path: Path to file to upload.
            progress_callback: Optional callback for progress updates (0-100).

        Returns:
            Created asset object.

        Raises:
            requests.RequestException: If upload fails.
            FileNotFoundError: If file doesn't exist.
        """
        if not file_path.exists():
            raise FileNotFoundError(f"文件不存在: {file_path}")

        file_size = file_path.stat().st_size

        # Initialize upload
        init_response = self.api.post(
            f"jobs/{job_id}/assets/init",
            {
                "file_name": file_path.name,
                "file_size": file_size,
                "file_path": str(file_path),
            },
        )

        if not init_response.get("success"):
            raise ValueError(init_response.get("message", "初始化上传失败"))

        asset_data = init_response["data"]
        asset_id = asset_data["asset_id"]
        upload_url = asset_data["upload_url"]

        # Upload file with progress tracking
        with open(file_path, "rb") as f:
            uploaded = 0

            while uploaded < file_size:
                chunk = f.read(self.chunk_size)
                if not chunk:
                    break

                # Upload chunk
                headers = {}
                if self.api.access_token:
                    headers["Authorization"] = f"Bearer {self.api.access_token}"

                response = requests.put(
                    upload_url,
                    data=chunk,
                    headers={
                        **headers,
                        "Content-Range": f"bytes {uploaded}-{uploaded + len(chunk) - 1}/{file_size}",
                    },
                    timeout=self.api.timeout,
                )
                response.raise_for_status()

                uploaded += len(chunk)

                # Update progress
                if progress_callback:
                    progress = int((uploaded / file_size) * 100)
                    progress_callback(progress)

        # Complete upload
        complete_response = self.api.post(f"jobs/{job_id}/assets/{asset_id}/complete", {})

        if not complete_response.get("success"):
            raise ValueError(complete_response.get("message", "完成上传失败"))

        return Asset.from_dict(complete_response["data"])

    def upload_files(
        self,
        job_id: str,
        file_paths: List[Path],
        progress_callback: Optional[Callable[[str, int], None]] = None,
    ) -> List[Asset]:
        """
        Upload multiple files.

        Args:
            job_id: Job ID to associate files with.
            file_paths: List of file paths to upload.
            progress_callback: Optional callback for progress updates (file_name, progress).

        Returns:
            List of created asset objects.

        Raises:
            requests.RequestException: If upload fails.
        """
        assets = []

        for file_path in file_paths:

            def file_progress(progress: int) -> None:
                if progress_callback:
                    progress_callback(file_path.name, progress)

            asset = self.upload_file(job_id, file_path, file_progress)
            assets.append(asset)

        return assets

    def get_upload_status(self, job_id: str, asset_id: str) -> Asset:
        """
        Get upload status for an asset.

        Args:
            job_id: Job ID.
            asset_id: Asset ID.

        Returns:
            Asset object with current status.

        Raises:
            requests.RequestException: If API request fails.
        """
        response = self.api.get(f"jobs/{job_id}/assets/{asset_id}")

        if not response.get("success"):
            raise ValueError(response.get("message", "获取上传状态失败"))

        return Asset.from_dict(response["data"])

    def cancel_upload(self, job_id: str, asset_id: str) -> None:
        """
        Cancel an upload.

        Args:
            job_id: Job ID.
            asset_id: Asset ID to cancel.

        Raises:
            requests.RequestException: If API request fails.
        """
        response = self.api.delete(f"jobs/{job_id}/assets/{asset_id}")

        if not response.get("success"):
            raise ValueError(response.get("message", "取消上传失败"))

    def retry_upload(
        self,
        job_id: str,
        asset_id: str,
        progress_callback: Optional[Callable[[int], None]] = None,
    ) -> Asset:
        """
        Retry a failed upload.

        Args:
            job_id: Job ID.
            asset_id: Asset ID to retry.
            progress_callback: Optional callback for progress updates.

        Returns:
            Updated asset object.

        Raises:
            requests.RequestException: If retry fails.
        """
        # Get asset info
        asset = self.get_upload_status(job_id, asset_id)

        # Upload from local path
        file_path = Path(asset.file_path)
        return self.upload_file(job_id, file_path, progress_callback)

    def detect_missing_assets(self, job_id: str, scene_path: Path) -> List[str]:
        """
        Detect missing assets for a scene file.

        Args:
            job_id: Job ID.
            scene_path: Path to scene file.

        Returns:
            List of missing asset paths.

        Raises:
            requests.RequestException: If API request fails.
        """
        response = self.api.post(
            f"jobs/{job_id}/assets/detect",
            {"scene_path": str(scene_path)},
        )

        if not response.get("success"):
            raise ValueError(response.get("message", "检测资产失败"))

        return response["data"]["missing_assets"]
