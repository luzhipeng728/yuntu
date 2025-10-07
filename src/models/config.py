"""Configuration-related data models."""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from pathlib import Path
from typing import Any, Dict, List, Optional

from src.models.base_model import BaseModel


class SoftwareType(Enum):
    """Supported 3D software types."""

    MAYA = "maya"
    MAX = "3dsmax"
    BLENDER = "blender"
    C4D = "cinema4d"
    UNREAL = "unreal"


class ThemeMode(Enum):
    """Application theme mode."""

    DARK = "dark"
    LIGHT = "light"


class Language(Enum):
    """Supported languages."""

    ZH_CN = "zh_CN"
    EN_US = "en_US"


@dataclass
class SoftwareConfig(BaseModel):
    """Software configuration model."""

    config_id: str
    user_id: str
    software: SoftwareType
    install_path: Path
    version: str
    plugins: List[str] = field(default_factory=list)
    project_path: Optional[Path] = None
    auto_detect: bool = True
    is_valid: bool = True
    last_verified_at: Optional[datetime] = None
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)

    def __post_init__(self) -> None:
        """Initialize BaseModel."""
        BaseModel.__init__(self)
        # Convert string paths to Path objects
        if isinstance(self.install_path, str):
            self.install_path = Path(self.install_path)
        if isinstance(self.project_path, str):
            self.project_path = Path(self.project_path)

    def validate(self) -> List[str]:
        """Validate software config data."""
        errors = []

        if not self.install_path.exists():
            errors.append(f"软件安装路径不存在: {self.install_path}")

        if self.project_path and not self.project_path.exists():
            errors.append(f"项目路径不存在: {self.project_path}")

        if not self.version:
            errors.append("软件版本不能为空")

        return errors

    def to_dict(self) -> Dict[str, Any]:
        """Serialize to dictionary."""
        return {
            "config_id": self.config_id,
            "user_id": self.user_id,
            "software": self.software.value,
            "install_path": str(self.install_path),
            "version": self.version,
            "plugins": self.plugins,
            "project_path": str(self.project_path) if self.project_path else None,
            "auto_detect": self.auto_detect,
            "is_valid": self.is_valid,
            "last_verified_at": self.last_verified_at.isoformat()
            if self.last_verified_at
            else None,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat(),
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "SoftwareConfig":
        """Deserialize from dictionary."""
        return cls(
            config_id=data["config_id"],
            user_id=data["user_id"],
            software=SoftwareType(data["software"]),
            install_path=Path(data["install_path"]),
            version=data["version"],
            plugins=data.get("plugins", []),
            project_path=Path(data["project_path"]) if data.get("project_path") else None,
            auto_detect=data.get("auto_detect", True),
            is_valid=data.get("is_valid", True),
            last_verified_at=datetime.fromisoformat(data["last_verified_at"])
            if data.get("last_verified_at")
            else None,
            created_at=datetime.fromisoformat(data["created_at"]),
            updated_at=datetime.fromisoformat(data["updated_at"]),
        )


@dataclass
class AppSettings(BaseModel):
    """Application settings model."""

    user_id: str
    theme: ThemeMode = ThemeMode.DARK
    language: Language = Language.ZH_CN
    auto_login: bool = False
    remember_password: bool = False
    auto_start_upload: bool = True
    auto_start_download: bool = True
    download_path: Path = field(default_factory=lambda: Path.home() / "Downloads")
    max_concurrent_uploads: int = 3
    max_concurrent_downloads: int = 3
    notification_enabled: bool = True
    sound_enabled: bool = True
    updated_at: datetime = field(default_factory=datetime.now)

    def __post_init__(self) -> None:
        """Initialize BaseModel."""
        BaseModel.__init__(self)
        # Convert string path to Path object
        if isinstance(self.download_path, str):
            self.download_path = Path(self.download_path)

    def validate(self) -> List[str]:
        """Validate app settings data."""
        errors = []

        if self.max_concurrent_uploads <= 0 or self.max_concurrent_uploads > 10:
            errors.append("最大并发上传数必须在1-10之间")

        if self.max_concurrent_downloads <= 0 or self.max_concurrent_downloads > 10:
            errors.append("最大并发下载数必须在1-10之间")

        if not self.download_path.exists():
            errors.append(f"下载路径不存在: {self.download_path}")

        return errors

    def to_dict(self) -> Dict[str, Any]:
        """Serialize to dictionary."""
        return {
            "user_id": self.user_id,
            "theme": self.theme.value,
            "language": self.language.value,
            "auto_login": self.auto_login,
            "remember_password": self.remember_password,
            "auto_start_upload": self.auto_start_upload,
            "auto_start_download": self.auto_start_download,
            "download_path": str(self.download_path),
            "max_concurrent_uploads": self.max_concurrent_uploads,
            "max_concurrent_downloads": self.max_concurrent_downloads,
            "notification_enabled": self.notification_enabled,
            "sound_enabled": self.sound_enabled,
            "updated_at": self.updated_at.isoformat(),
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "AppSettings":
        """Deserialize from dictionary."""
        return cls(
            user_id=data["user_id"],
            theme=ThemeMode(data.get("theme", "dark")),
            language=Language(data.get("language", "zh_CN")),
            auto_login=data.get("auto_login", False),
            remember_password=data.get("remember_password", False),
            auto_start_upload=data.get("auto_start_upload", True),
            auto_start_download=data.get("auto_start_download", True),
            download_path=Path(data.get("download_path", str(Path.home() / "Downloads"))),
            max_concurrent_uploads=data.get("max_concurrent_uploads", 3),
            max_concurrent_downloads=data.get("max_concurrent_downloads", 3),
            notification_enabled=data.get("notification_enabled", True),
            sound_enabled=data.get("sound_enabled", True),
            updated_at=datetime.fromisoformat(data["updated_at"]),
        )
