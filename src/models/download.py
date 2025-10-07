"""Download-related data models."""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from pathlib import Path
from typing import Any, Dict, List, Optional

from src.models.base_model import BaseModel


class DownloadStatus(Enum):
    """Download status."""

    PENDING = "pending"
    DOWNLOADING = "downloading"
    PAUSED = "paused"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


class DownloadType(Enum):
    """Download type."""

    RENDER_OUTPUT = "render_output"
    SCENE_FILE = "scene_file"
    LOG_FILE = "log_file"
    OTHER = "other"


@dataclass
class Download(BaseModel):
    """Download task model."""

    download_id: str
    job_id: str
    user_id: str
    file_name: str
    file_size: int
    file_type: DownloadType
    remote_url: str
    local_path: Path
    status: DownloadStatus
    progress: int = 0
    downloaded_size: int = 0
    download_speed: int = 0  # bytes per second
    time_remaining_estimate: Optional[int] = None  # seconds
    error_message: Optional[str] = None
    created_at: datetime = field(default_factory=datetime.now)
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    updated_at: datetime = field(default_factory=datetime.now)

    def __post_init__(self) -> None:
        """Initialize BaseModel."""
        BaseModel.__init__(self)
        # Convert string path to Path object
        if isinstance(self.local_path, str):
            self.local_path = Path(self.local_path)

    def validate(self) -> List[str]:
        """Validate download data."""
        errors = []

        if self.file_size <= 0:
            errors.append("文件大小必须大于0")

        if not 0 <= self.progress <= 100:
            errors.append("下载进度必须在0-100之间")

        if self.downloaded_size > self.file_size:
            errors.append("已下载大小不能超过文件总大小")

        if self.download_speed < 0:
            errors.append("下载速度不能为负数")

        if not self.remote_url:
            errors.append("远程URL不能为空")

        return errors

    def can_transition_to(self, new_status: DownloadStatus) -> bool:
        """Check if status transition is allowed."""
        allowed_transitions = {
            DownloadStatus.PENDING: [DownloadStatus.DOWNLOADING, DownloadStatus.CANCELLED],
            DownloadStatus.DOWNLOADING: [
                DownloadStatus.PAUSED,
                DownloadStatus.COMPLETED,
                DownloadStatus.FAILED,
                DownloadStatus.CANCELLED,
            ],
            DownloadStatus.PAUSED: [
                DownloadStatus.DOWNLOADING,
                DownloadStatus.CANCELLED,
            ],
            DownloadStatus.COMPLETED: [],
            DownloadStatus.FAILED: [DownloadStatus.DOWNLOADING],  # Allow retry
            DownloadStatus.CANCELLED: [],
        }

        return new_status in allowed_transitions.get(self.status, [])

    def update_status(self, new_status: DownloadStatus) -> None:
        """Update status with validation."""
        if not self.can_transition_to(new_status):
            raise ValueError(f"Cannot transition from {self.status} to {new_status}")

        self.status = new_status
        self.updated_at = datetime.now()
        self.notify_change()

    def to_dict(self) -> Dict[str, Any]:
        """Serialize to dictionary."""
        return {
            "download_id": self.download_id,
            "job_id": self.job_id,
            "user_id": self.user_id,
            "file_name": self.file_name,
            "file_size": self.file_size,
            "file_type": self.file_type.value,
            "remote_url": self.remote_url,
            "local_path": str(self.local_path),
            "status": self.status.value,
            "progress": self.progress,
            "downloaded_size": self.downloaded_size,
            "download_speed": self.download_speed,
            "time_remaining_estimate": self.time_remaining_estimate,
            "error_message": self.error_message,
            "created_at": self.created_at.isoformat(),
            "started_at": self.started_at.isoformat() if self.started_at else None,
            "completed_at": self.completed_at.isoformat() if self.completed_at else None,
            "updated_at": self.updated_at.isoformat(),
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Download":
        """Deserialize from dictionary."""
        return cls(
            download_id=data["download_id"],
            job_id=data["job_id"],
            user_id=data["user_id"],
            file_name=data["file_name"],
            file_size=data["file_size"],
            file_type=DownloadType(data["file_type"]),
            remote_url=data["remote_url"],
            local_path=Path(data["local_path"]),
            status=DownloadStatus(data["status"]),
            progress=data.get("progress", 0),
            downloaded_size=data.get("downloaded_size", 0),
            download_speed=data.get("download_speed", 0),
            time_remaining_estimate=data.get("time_remaining_estimate"),
            error_message=data.get("error_message"),
            created_at=datetime.fromisoformat(data["created_at"]),
            started_at=datetime.fromisoformat(data["started_at"])
            if data.get("started_at")
            else None,
            completed_at=datetime.fromisoformat(data["completed_at"])
            if data.get("completed_at")
            else None,
            updated_at=datetime.fromisoformat(data["updated_at"]),
        )
