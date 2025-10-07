"""Render job service for job management and monitoring."""

from typing import Dict, List, Optional

from src.models.render_job import Asset, JobStatus, RenderJob, RenderLog
from src.services.api_service import APIService


class JobService:
    """
    Render job service handling job lifecycle and monitoring.

    Features:
    - Create and submit render jobs
    - Job status monitoring
    - Job control (pause, resume, cancel)
    - Asset management
    - Log retrieval
    """

    def __init__(self, api_service: APIService) -> None:
        """
        Initialize job service.

        Args:
            api_service: Base API service instance.
        """
        self.api = api_service

    def create_job(self, job_data: Dict[str, any]) -> RenderJob:
        """
        Create a new render job.

        Args:
            job_data: Job creation data.

        Returns:
            Created render job object.

        Raises:
            requests.RequestException: If API request fails.
        """
        response = self.api.post("jobs", job_data)

        if not response.get("success"):
            raise ValueError(response.get("message", "创建任务失败"))

        return RenderJob.from_dict(response["data"])

    def get_job(self, job_id: str) -> RenderJob:
        """
        Get render job details.

        Args:
            job_id: Job ID.

        Returns:
            Render job object.

        Raises:
            requests.RequestException: If API request fails.
        """
        response = self.api.get(f"jobs/{job_id}")

        if not response.get("success"):
            raise ValueError(response.get("message", "获取任务失败"))

        return RenderJob.from_dict(response["data"])

    def get_jobs(
        self,
        status: Optional[JobStatus] = None,
        page: int = 1,
        page_size: int = 20,
    ) -> Dict[str, any]:
        """
        Get list of render jobs with pagination.

        Args:
            status: Filter by job status.
            page: Page number (1-indexed).
            page_size: Number of items per page.

        Returns:
            Dictionary with jobs list and pagination info.

        Raises:
            requests.RequestException: If API request fails.
        """
        params = {"page": page, "page_size": page_size}
        if status:
            params["status"] = status.value

        response = self.api.get("jobs", params)

        if not response.get("success"):
            raise ValueError(response.get("message", "获取任务列表失败"))

        jobs = [RenderJob.from_dict(item) for item in response["data"]["items"]]

        return {
            "jobs": jobs,
            "total": response["data"]["total"],
            "page": response["data"]["page"],
            "page_size": response["data"]["page_size"],
        }

    def pause_job(self, job_id: str) -> RenderJob:
        """
        Pause a running job.

        Args:
            job_id: Job ID to pause.

        Returns:
            Updated render job object.

        Raises:
            requests.RequestException: If API request fails.
        """
        response = self.api.post(f"jobs/{job_id}/pause", {})

        if not response.get("success"):
            raise ValueError(response.get("message", "暂停任务失败"))

        return RenderJob.from_dict(response["data"])

    def resume_job(self, job_id: str) -> RenderJob:
        """
        Resume a paused job.

        Args:
            job_id: Job ID to resume.

        Returns:
            Updated render job object.

        Raises:
            requests.RequestException: If API request fails.
        """
        response = self.api.post(f"jobs/{job_id}/resume", {})

        if not response.get("success"):
            raise ValueError(response.get("message", "恢复任务失败"))

        return RenderJob.from_dict(response["data"])

    def cancel_job(self, job_id: str) -> RenderJob:
        """
        Cancel a job.

        Args:
            job_id: Job ID to cancel.

        Returns:
            Updated render job object.

        Raises:
            requests.RequestException: If API request fails.
        """
        response = self.api.post(f"jobs/{job_id}/cancel", {})

        if not response.get("success"):
            raise ValueError(response.get("message", "取消任务失败"))

        return RenderJob.from_dict(response["data"])

    def delete_job(self, job_id: str) -> None:
        """
        Delete a job.

        Args:
            job_id: Job ID to delete.

        Raises:
            requests.RequestException: If API request fails.
        """
        response = self.api.delete(f"jobs/{job_id}")

        if not response.get("success"):
            raise ValueError(response.get("message", "删除任务失败"))

    def get_job_assets(self, job_id: str) -> List[Asset]:
        """
        Get assets for a job.

        Args:
            job_id: Job ID.

        Returns:
            List of asset objects.

        Raises:
            requests.RequestException: If API request fails.
        """
        response = self.api.get(f"jobs/{job_id}/assets")

        if not response.get("success"):
            raise ValueError(response.get("message", "获取资产列表失败"))

        return [Asset.from_dict(item) for item in response["data"]]

    def get_job_logs(
        self, job_id: str, page: int = 1, page_size: int = 100
    ) -> Dict[str, any]:
        """
        Get logs for a job.

        Args:
            job_id: Job ID.
            page: Page number (1-indexed).
            page_size: Number of items per page.

        Returns:
            Dictionary with logs list and pagination info.

        Raises:
            requests.RequestException: If API request fails.
        """
        params = {"page": page, "page_size": page_size}
        response = self.api.get(f"jobs/{job_id}/logs", params)

        if not response.get("success"):
            raise ValueError(response.get("message", "获取日志失败"))

        logs = [RenderLog.from_dict(item) for item in response["data"]["items"]]

        return {
            "logs": logs,
            "total": response["data"]["total"],
            "page": response["data"]["page"],
            "page_size": response["data"]["page_size"],
        }

    def update_budget(self, job_id: str, budget_limit: float) -> RenderJob:
        """
        Update job budget limit.

        Args:
            job_id: Job ID.
            budget_limit: New budget limit.

        Returns:
            Updated render job object.

        Raises:
            requests.RequestException: If API request fails.
        """
        response = self.api.put(f"jobs/{job_id}/budget", {"budget_limit": budget_limit})

        if not response.get("success"):
            raise ValueError(response.get("message", "更新预算失败"))

        return RenderJob.from_dict(response["data"])

    def get_job_statistics(self) -> Dict[str, any]:
        """
        Get job statistics summary.

        Returns:
            Dictionary with statistics data.

        Raises:
            requests.RequestException: If API request fails.
        """
        response = self.api.get("jobs/statistics")

        if not response.get("success"):
            raise ValueError(response.get("message", "获取统计数据失败"))

        return response["data"]
