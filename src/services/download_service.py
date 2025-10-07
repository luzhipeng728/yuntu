"""Download service for render output downloads with progress tracking."""

from pathlib import Path
from typing import Callable, Dict, List, Optional

import requests

from src.models.download import Download, DownloadStatus
from src.services.api_service import APIService


class DownloadService:
    """
    Download service handling file downloads with progress tracking.

    Features:
    - Resumable downloads
    - Download progress tracking
    - Pause/resume support
    - Multi-file batch download
    - Download speed calculation
    """

    def __init__(self, api_service: APIService) -> None:
        """
        Initialize download service.

        Args:
            api_service: Base API service instance.
        """
        self.api = api_service
        self.chunk_size = 1024 * 1024  # 1MB chunks

    def create_download(self, job_id: str, output_files: List[str]) -> Download:
        """
        Create a download task for job outputs.

        Args:
            job_id: Job ID to download outputs from.
            output_files: List of output file names.

        Returns:
            Created download object.

        Raises:
            requests.RequestException: If API request fails.
        """
        response = self.api.post(
            "downloads",
            {"job_id": job_id, "output_files": output_files},
        )

        if not response.get("success"):
            raise ValueError(response.get("message", "创建下载任务失败"))

        return Download.from_dict(response["data"])

    def download_file(
        self,
        download: Download,
        progress_callback: Optional[Callable[[int], None]] = None,
    ) -> None:
        """
        Download a file with progress tracking.

        Args:
            download: Download object.
            progress_callback: Optional callback for progress updates (0-100).

        Raises:
            requests.RequestException: If download fails.
        """
        # Ensure local directory exists
        download.local_path.parent.mkdir(parents=True, exist_ok=True)

        # Check if partial file exists (for resume)
        downloaded_size = 0
        if download.local_path.exists():
            downloaded_size = download.local_path.stat().st_size

        # Set up headers for resume
        headers = {}
        if self.api.access_token:
            headers["Authorization"] = f"Bearer {self.api.access_token}"

        if downloaded_size > 0 and downloaded_size < download.file_size:
            headers["Range"] = f"bytes={downloaded_size}-"

        # Download file
        response = requests.get(
            download.remote_url,
            headers=headers,
            stream=True,
            timeout=self.api.timeout,
        )
        response.raise_for_status()

        # Write to file
        mode = "ab" if downloaded_size > 0 else "wb"
        with open(download.local_path, mode) as f:
            for chunk in response.iter_content(chunk_size=self.chunk_size):
                if chunk:
                    f.write(chunk)
                    downloaded_size += len(chunk)

                    # Update progress
                    if progress_callback:
                        progress = int((downloaded_size / download.file_size) * 100)
                        progress_callback(progress)

        # Update download status
        self.update_download_status(download.download_id, DownloadStatus.COMPLETED)

    def get_download(self, download_id: str) -> Download:
        """
        Get download details.

        Args:
            download_id: Download ID.

        Returns:
            Download object.

        Raises:
            requests.RequestException: If API request fails.
        """
        response = self.api.get(f"downloads/{download_id}")

        if not response.get("success"):
            raise ValueError(response.get("message", "获取下载任务失败"))

        return Download.from_dict(response["data"])

    def get_downloads(
        self,
        status: Optional[DownloadStatus] = None,
        page: int = 1,
        page_size: int = 20,
    ) -> Dict[str, any]:
        """
        Get list of downloads with pagination.

        Args:
            status: Filter by download status.
            page: Page number (1-indexed).
            page_size: Number of items per page.

        Returns:
            Dictionary with downloads list and pagination info.

        Raises:
            requests.RequestException: If API request fails.
        """
        params = {"page": page, "page_size": page_size}
        if status:
            params["status"] = status.value

        response = self.api.get("downloads", params)

        if not response.get("success"):
            raise ValueError(response.get("message", "获取下载列表失败"))

        downloads = [Download.from_dict(item) for item in response["data"]["items"]]

        return {
            "downloads": downloads,
            "total": response["data"]["total"],
            "page": response["data"]["page"],
            "page_size": response["data"]["page_size"],
        }

    def pause_download(self, download_id: str) -> Download:
        """
        Pause a download.

        Args:
            download_id: Download ID to pause.

        Returns:
            Updated download object.

        Raises:
            requests.RequestException: If API request fails.
        """
        response = self.api.post(f"downloads/{download_id}/pause", {})

        if not response.get("success"):
            raise ValueError(response.get("message", "暂停下载失败"))

        return Download.from_dict(response["data"])

    def resume_download(
        self,
        download_id: str,
        progress_callback: Optional[Callable[[int], None]] = None,
    ) -> Download:
        """
        Resume a paused download.

        Args:
            download_id: Download ID to resume.
            progress_callback: Optional callback for progress updates.

        Returns:
            Updated download object.

        Raises:
            requests.RequestException: If API request fails.
        """
        # Get download info
        download = self.get_download(download_id)

        # Resume download
        self.download_file(download, progress_callback)

        return self.get_download(download_id)

    def cancel_download(self, download_id: str) -> None:
        """
        Cancel a download.

        Args:
            download_id: Download ID to cancel.

        Raises:
            requests.RequestException: If API request fails.
        """
        response = self.api.post(f"downloads/{download_id}/cancel", {})

        if not response.get("success"):
            raise ValueError(response.get("message", "取消下载失败"))

    def delete_download(self, download_id: str) -> None:
        """
        Delete a download record.

        Args:
            download_id: Download ID to delete.

        Raises:
            requests.RequestException: If API request fails.
        """
        response = self.api.delete(f"downloads/{download_id}")

        if not response.get("success"):
            raise ValueError(response.get("message", "删除下载记录失败"))

    def update_download_status(
        self, download_id: str, status: DownloadStatus
    ) -> Download:
        """
        Update download status.

        Args:
            download_id: Download ID.
            status: New download status.

        Returns:
            Updated download object.

        Raises:
            requests.RequestException: If API request fails.
        """
        response = self.api.put(
            f"downloads/{download_id}/status",
            {"status": status.value},
        )

        if not response.get("success"):
            raise ValueError(response.get("message", "更新下载状态失败"))

        return Download.from_dict(response["data"])

    def get_job_outputs(self, job_id: str) -> List[Dict[str, any]]:
        """
        Get available output files for a job.

        Args:
            job_id: Job ID.

        Returns:
            List of output file information.

        Raises:
            requests.RequestException: If API request fails.
        """
        response = self.api.get(f"jobs/{job_id}/outputs")

        if not response.get("success"):
            raise ValueError(response.get("message", "获取输出文件失败"))

        return response["data"]
