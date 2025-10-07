"""Render job related data models."""

from dataclasses import dataclass, field
from datetime import datetime, timedelta
from decimal import Decimal
from enum import Enum
from typing import Any, Dict, List, Optional, Tuple

from src.models.base_model import BaseModel


class JobStatus(Enum):
    """Render job status."""

    QUEUED = "queued"
    UPLOADING = "uploading"
    RENDERING = "rendering"
    PAUSED = "paused"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


class AssetType(Enum):
    """Asset file type."""

    SCENE = "scene"
    TEXTURE = "texture"
    MODEL = "model"
    CACHE = "cache"
    OTHER = "other"


class UploadStatus(Enum):
    """Asset upload status."""

    PENDING = "pending"
    UPLOADING = "uploading"
    UPLOADED = "uploaded"
    FAILED = "failed"


class LogLevel(Enum):
    """Log level."""

    DEBUG = "debug"
    INFO = "info"
    WARNING = "warning"
    ERROR = "error"


@dataclass
class RenderConfig:
    """Render configuration."""

    resolution: Tuple[int, int] = (1920, 1080)
    frame_range: Optional[Tuple[int, int, int]] = None  # (start, end, step)
    frame_timeout: Optional[int] = None  # Max seconds per frame
    plugins: List[str] = field(default_factory=list)
    custom_params: Dict[str, Any] = field(default_factory=dict)


@dataclass
class RenderJob(BaseModel):
    """Render job model."""

    job_id: str
    user_id: str
    scene_name: str
    software: str
    renderer: str
    status: JobStatus
    progress: int = 0
    frames_completed: int = 0
    frames_total: int = 0
    time_elapsed: timedelta = field(default_factory=timedelta)
    time_remaining_estimate: Optional[timedelta] = None
    cost: Decimal = Decimal("0")
    cost_estimate: Optional[Decimal] = None
    budget_limit: Optional[Decimal] = None
    submitted_at: datetime = field(default_factory=datetime.now)
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    config: RenderConfig = field(default_factory=RenderConfig)
    error_message: Optional[str] = None

    def __post_init__(self) -> None:
        """Initialize BaseModel."""
        BaseModel.__init__(self)

    def validate(self) -> List[str]:
        """Validate render job data."""
        errors = []

        if not 0 <= self.progress <= 100:
            errors.append("进度必须在0-100之间")

        if self.frames_completed > self.frames_total:
            errors.append("已完成帧数不能超过总帧数")

        if self.cost < 0:
            errors.append("费用不能为负数")

        if self.budget_limit is not None and self.budget_limit <= 0:
            errors.append("预算限额必须大于0")

        return errors

    def can_transition_to(self, new_status: JobStatus) -> bool:
        """Check if status transition is allowed."""
        allowed_transitions = {
            JobStatus.QUEUED: [JobStatus.UPLOADING, JobStatus.CANCELLED],
            JobStatus.UPLOADING: [
                JobStatus.RENDERING,
                JobStatus.FAILED,
                JobStatus.CANCELLED,
            ],
            JobStatus.RENDERING: [
                JobStatus.PAUSED,
                JobStatus.COMPLETED,
                JobStatus.FAILED,
                JobStatus.CANCELLED,
            ],
            JobStatus.PAUSED: [JobStatus.RENDERING, JobStatus.CANCELLED],
            JobStatus.COMPLETED: [],
            JobStatus.FAILED: [],
            JobStatus.CANCELLED: [],
        }

        return new_status in allowed_transitions.get(self.status, [])

    def update_status(self, new_status: JobStatus) -> None:
        """Update status with validation."""
        if not self.can_transition_to(new_status):
            raise ValueError(f"Cannot transition from {self.status} to {new_status}")

        self.status = new_status
        self.notify_change()

    def to_dict(self) -> Dict[str, Any]:
        """Serialize to dictionary."""
        return {
            "job_id": self.job_id,
            "user_id": self.user_id,
            "scene_name": self.scene_name,
            "software": self.software,
            "renderer": self.renderer,
            "status": self.status.value,
            "progress": self.progress,
            "frames_completed": self.frames_completed,
            "frames_total": self.frames_total,
            "time_elapsed": int(self.time_elapsed.total_seconds()),
            "time_remaining_estimate": int(self.time_remaining_estimate.total_seconds())
            if self.time_remaining_estimate
            else None,
            "cost": str(self.cost),
            "cost_estimate": str(self.cost_estimate) if self.cost_estimate else None,
            "budget_limit": str(self.budget_limit) if self.budget_limit else None,
            "submitted_at": self.submitted_at.isoformat(),
            "started_at": self.started_at.isoformat() if self.started_at else None,
            "completed_at": self.completed_at.isoformat() if self.completed_at else None,
            "config": {
                "resolution": list(self.config.resolution),
                "frame_range": list(self.config.frame_range)
                if self.config.frame_range
                else None,
                "frame_timeout": self.config.frame_timeout,
                "plugins": self.config.plugins,
                "custom_params": self.config.custom_params,
            },
            "error_message": self.error_message,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "RenderJob":
        """Deserialize from dictionary."""
        config_data = data.get("config", {})
        config = RenderConfig(
            resolution=tuple(config_data.get("resolution", [1920, 1080])),  # type: ignore
            frame_range=tuple(config_data["frame_range"])  # type: ignore
            if config_data.get("frame_range")
            else None,
            frame_timeout=config_data.get("frame_timeout"),
            plugins=config_data.get("plugins", []),
            custom_params=config_data.get("custom_params", {}),
        )

        return cls(
            job_id=data["job_id"],
            user_id=data["user_id"],
            scene_name=data["scene_name"],
            software=data["software"],
            renderer=data["renderer"],
            status=JobStatus(data["status"]),
            progress=data.get("progress", 0),
            frames_completed=data.get("frames_completed", 0),
            frames_total=data.get("frames_total", 0),
            time_elapsed=timedelta(seconds=data.get("time_elapsed", 0)),
            time_remaining_estimate=timedelta(seconds=data["time_remaining_estimate"])
            if data.get("time_remaining_estimate")
            else None,
            cost=Decimal(data.get("cost", "0")),
            cost_estimate=Decimal(data["cost_estimate"]) if data.get("cost_estimate") else None,
            budget_limit=Decimal(data["budget_limit"]) if data.get("budget_limit") else None,
            submitted_at=datetime.fromisoformat(data["submitted_at"]),
            started_at=datetime.fromisoformat(data["started_at"]) if data.get("started_at") else None,
            completed_at=datetime.fromisoformat(data["completed_at"])
            if data.get("completed_at")
            else None,
            config=config,
            error_message=data.get("error_message"),
        )


@dataclass
class Asset(BaseModel):
    """Asset model representing a file required for rendering."""

    asset_id: str
    job_id: str
    file_path: str
    file_name: str
    file_size: int
    file_type: AssetType
    upload_status: UploadStatus
    upload_progress: int = 0
    missing: bool = False
    uploaded_at: Optional[datetime] = None

    def __post_init__(self) -> None:
        """Initialize BaseModel."""
        BaseModel.__init__(self)

    def validate(self) -> List[str]:
        """Validate asset data."""
        errors = []

        if self.file_size <= 0:
            errors.append("文件大小必须大于0")

        if not 0 <= self.upload_progress <= 100:
            errors.append("上传进度必须在0-100之间")

        return errors

    def to_dict(self) -> Dict[str, Any]:
        """Serialize to dictionary."""
        return {
            "asset_id": self.asset_id,
            "job_id": self.job_id,
            "file_path": self.file_path,
            "file_name": self.file_name,
            "file_size": self.file_size,
            "file_type": self.file_type.value,
            "upload_status": self.upload_status.value,
            "upload_progress": self.upload_progress,
            "missing": self.missing,
            "uploaded_at": self.uploaded_at.isoformat() if self.uploaded_at else None,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Asset":
        """Deserialize from dictionary."""
        return cls(
            asset_id=data["asset_id"],
            job_id=data["job_id"],
            file_path=data["file_path"],
            file_name=data["file_name"],
            file_size=data["file_size"],
            file_type=AssetType(data["file_type"]),
            upload_status=UploadStatus(data["upload_status"]),
            upload_progress=data.get("upload_progress", 0),
            missing=data.get("missing", False),
            uploaded_at=datetime.fromisoformat(data["uploaded_at"])
            if data.get("uploaded_at")
            else None,
        )


@dataclass
class RenderLog(BaseModel):
    """Render log model."""

    log_id: int
    job_id: str
    timestamp: datetime
    level: LogLevel
    message: str
    frame_number: Optional[int] = None

    def __post_init__(self) -> None:
        """Initialize BaseModel."""
        BaseModel.__init__(self)

    def validate(self) -> List[str]:
        """Validate log data."""
        errors = []

        if len(self.message) > 5000:
            errors.append("日志消息长度不能超过5000字符")

        return errors

    def to_dict(self) -> Dict[str, Any]:
        """Serialize to dictionary."""
        return {
            "log_id": self.log_id,
            "job_id": self.job_id,
            "timestamp": self.timestamp.isoformat(),
            "level": self.level.value,
            "message": self.message,
            "frame_number": self.frame_number,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "RenderLog":
        """Deserialize from dictionary."""
        return cls(
            log_id=data["log_id"],
            job_id=data["job_id"],
            timestamp=datetime.fromisoformat(data["timestamp"]),
            level=LogLevel(data["level"]),
            message=data["message"],
            frame_number=data.get("frame_number"),
        )
