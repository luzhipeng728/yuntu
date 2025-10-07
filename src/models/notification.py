"""Notification-related data models."""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Any, Dict, List, Optional

from src.models.base_model import BaseModel


class NotificationType(Enum):
    """Notification type."""

    JOB_COMPLETED = "job_completed"
    JOB_FAILED = "job_failed"
    UPLOAD_COMPLETED = "upload_completed"
    DOWNLOAD_COMPLETED = "download_completed"
    BALANCE_LOW = "balance_low"
    SYSTEM_ANNOUNCEMENT = "system_announcement"
    ACCOUNT_SECURITY = "account_security"
    OTHER = "other"


class NotificationPriority(Enum):
    """Notification priority level."""

    LOW = "low"
    NORMAL = "normal"
    HIGH = "high"
    URGENT = "urgent"


@dataclass
class Notification(BaseModel):
    """Notification model."""

    notification_id: str
    user_id: str
    type: NotificationType
    priority: NotificationPriority
    title: str
    message: str
    action_url: Optional[str] = None
    action_text: Optional[str] = None
    related_job_id: Optional[str] = None
    related_download_id: Optional[str] = None
    is_read: bool = False
    is_deleted: bool = False
    created_at: datetime = field(default_factory=datetime.now)
    read_at: Optional[datetime] = None
    expires_at: Optional[datetime] = None

    def __post_init__(self) -> None:
        """Initialize BaseModel."""
        BaseModel.__init__(self)

    def validate(self) -> List[str]:
        """Validate notification data."""
        errors = []

        if not self.title or len(self.title) > 100:
            errors.append("通知标题长度必须在1-100个字符之间")

        if not self.message or len(self.message) > 500:
            errors.append("通知消息长度必须在1-500个字符之间")

        if self.expires_at and self.expires_at < self.created_at:
            errors.append("过期时间不能早于创建时间")

        return errors

    def mark_as_read(self) -> None:
        """Mark notification as read."""
        if not self.is_read:
            self.is_read = True
            self.read_at = datetime.now()
            self.notify_change()

    def mark_as_deleted(self) -> None:
        """Mark notification as deleted."""
        if not self.is_deleted:
            self.is_deleted = True
            self.notify_change()

    def is_expired(self) -> bool:
        """Check if notification has expired."""
        if self.expires_at:
            return datetime.now() > self.expires_at
        return False

    def to_dict(self) -> Dict[str, Any]:
        """Serialize to dictionary."""
        return {
            "notification_id": self.notification_id,
            "user_id": self.user_id,
            "type": self.type.value,
            "priority": self.priority.value,
            "title": self.title,
            "message": self.message,
            "action_url": self.action_url,
            "action_text": self.action_text,
            "related_job_id": self.related_job_id,
            "related_download_id": self.related_download_id,
            "is_read": self.is_read,
            "is_deleted": self.is_deleted,
            "created_at": self.created_at.isoformat(),
            "read_at": self.read_at.isoformat() if self.read_at else None,
            "expires_at": self.expires_at.isoformat() if self.expires_at else None,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Notification":
        """Deserialize from dictionary."""
        return cls(
            notification_id=data["notification_id"],
            user_id=data["user_id"],
            type=NotificationType(data["type"]),
            priority=NotificationPriority(data.get("priority", "normal")),
            title=data["title"],
            message=data["message"],
            action_url=data.get("action_url"),
            action_text=data.get("action_text"),
            related_job_id=data.get("related_job_id"),
            related_download_id=data.get("related_download_id"),
            is_read=data.get("is_read", False),
            is_deleted=data.get("is_deleted", False),
            created_at=datetime.fromisoformat(data["created_at"]),
            read_at=datetime.fromisoformat(data["read_at"]) if data.get("read_at") else None,
            expires_at=datetime.fromisoformat(data["expires_at"])
            if data.get("expires_at")
            else None,
        )
