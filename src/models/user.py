"""User-related data models."""

import re
from dataclasses import dataclass, field
from datetime import datetime
from decimal import Decimal
from enum import Enum
from typing import Any, Dict, List, Optional

from src.models.base_model import BaseModel


class VerificationStatus(Enum):
    """User verification status."""

    NONE = "none"
    INDIVIDUAL = "individual"
    ENTERPRISE = "enterprise"


class AccountStatus(Enum):
    """Account status."""

    ACTIVE = "active"
    FROZEN = "frozen"


@dataclass
class SubAccountPermissions:
    """Permissions for a sub-account."""

    cost_quota: Optional[Decimal] = None  # Maximum spending limit
    task_quota: Optional[int] = None  # Maximum jobs per period
    can_create_sub_accounts: bool = False


@dataclass
class User(BaseModel):
    """User model representing an authenticated user account."""

    user_id: str
    phone: str
    nickname: str
    wechat_id: Optional[str] = None
    avatar_url: Optional[str] = None
    balance: Decimal = Decimal("0")
    verification_status: VerificationStatus = VerificationStatus.NONE
    verification_data: Optional[Dict[str, Any]] = None
    created_at: datetime = field(default_factory=datetime.now)
    last_login_at: datetime = field(default_factory=datetime.now)

    def __post_init__(self) -> None:
        """Initialize BaseModel."""
        BaseModel.__init__(self)

    def validate(self) -> List[str]:
        """Validate user data."""
        errors = []

        # Phone validation - Chinese mobile phone pattern
        if not re.match(r"^1[3-9]\d{9}$", self.phone):
            errors.append("手机号格式不正确")

        # Nickname length validation
        if not (1 <= len(self.nickname) <= 20):
            errors.append("昵称长度必须在1-20个字符之间")

        # Balance validation
        if self.balance < 0:
            errors.append("余额不能为负数")

        return errors

    def to_dict(self) -> Dict[str, Any]:
        """Serialize to dictionary."""
        return {
            "user_id": self.user_id,
            "phone": self.phone,
            "nickname": self.nickname,
            "wechat_id": self.wechat_id,
            "avatar_url": self.avatar_url,
            "balance": str(self.balance),
            "verification_status": self.verification_status.value,
            "verification_data": self.verification_data,
            "created_at": self.created_at.isoformat(),
            "last_login_at": self.last_login_at.isoformat(),
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "User":
        """Deserialize from dictionary."""
        return cls(
            user_id=data["user_id"],
            phone=data["phone"],
            nickname=data["nickname"],
            wechat_id=data.get("wechat_id"),
            avatar_url=data.get("avatar_url"),
            balance=Decimal(data.get("balance", "0")),
            verification_status=VerificationStatus(
                data.get("verification_status", "none")
            ),
            verification_data=data.get("verification_data"),
            created_at=datetime.fromisoformat(data["created_at"]),
            last_login_at=datetime.fromisoformat(data["last_login_at"]),
        )


@dataclass
class SubAccount(BaseModel):
    """Sub-account model representing a child account."""

    sub_account_id: str
    parent_user_id: str
    nickname: str
    phone: str
    avatar_url: Optional[str] = None
    permissions: SubAccountPermissions = field(default_factory=SubAccountPermissions)
    status: AccountStatus = AccountStatus.ACTIVE
    total_cost: Decimal = Decimal("0")
    total_tasks: int = 0
    created_at: datetime = field(default_factory=datetime.now)

    def __post_init__(self) -> None:
        """Initialize BaseModel."""
        BaseModel.__init__(self)

    def validate(self) -> List[str]:
        """Validate sub-account data."""
        errors = []

        # Phone validation
        if not re.match(r"^1[3-9]\d{9}$", self.phone):
            errors.append("手机号格式不正确")

        # Cost quota validation
        if self.permissions.cost_quota is not None and self.permissions.cost_quota < 0:
            errors.append("费用限额不能为负数")

        # Task quota validation
        if self.permissions.task_quota is not None and self.permissions.task_quota <= 0:
            errors.append("任务限额必须大于0")

        return errors

    def to_dict(self) -> Dict[str, Any]:
        """Serialize to dictionary."""
        return {
            "sub_account_id": self.sub_account_id,
            "parent_user_id": self.parent_user_id,
            "nickname": self.nickname,
            "phone": self.phone,
            "avatar_url": self.avatar_url,
            "permissions": {
                "cost_quota": str(self.permissions.cost_quota)
                if self.permissions.cost_quota
                else None,
                "task_quota": self.permissions.task_quota,
                "can_create_sub_accounts": self.permissions.can_create_sub_accounts,
            },
            "status": self.status.value,
            "total_cost": str(self.total_cost),
            "total_tasks": self.total_tasks,
            "created_at": self.created_at.isoformat(),
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "SubAccount":
        """Deserialize from dictionary."""
        permissions_data = data.get("permissions", {})
        permissions = SubAccountPermissions(
            cost_quota=Decimal(permissions_data["cost_quota"])
            if permissions_data.get("cost_quota")
            else None,
            task_quota=permissions_data.get("task_quota"),
            can_create_sub_accounts=permissions_data.get("can_create_sub_accounts", False),
        )

        return cls(
            sub_account_id=data["sub_account_id"],
            parent_user_id=data["parent_user_id"],
            nickname=data["nickname"],
            phone=data["phone"],
            avatar_url=data.get("avatar_url"),
            permissions=permissions,
            status=AccountStatus(data.get("status", "active")),
            total_cost=Decimal(data.get("total_cost", "0")),
            total_tasks=data.get("total_tasks", 0),
            created_at=datetime.fromisoformat(data["created_at"]),
        )


@dataclass
class Device(BaseModel):
    """Device model representing a logged-in session."""

    device_id: str
    user_id: str
    device_name: str
    ip_address: str
    login_at: datetime = field(default_factory=datetime.now)
    last_active_at: datetime = field(default_factory=datetime.now)
    is_current: bool = False

    def __post_init__(self) -> None:
        """Initialize BaseModel."""
        BaseModel.__init__(self)

    def validate(self) -> List[str]:
        """Validate device data."""
        errors = []

        # IP address validation (basic IPv4/IPv6)
        ipv4_pattern = r"^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$"
        ipv6_pattern = r"^[0-9a-fA-F:]+$"

        if not (
            re.match(ipv4_pattern, self.ip_address) or re.match(ipv6_pattern, self.ip_address)
        ):
            errors.append("IP地址格式不正确")

        return errors

    def to_dict(self) -> Dict[str, Any]:
        """Serialize to dictionary."""
        return {
            "device_id": self.device_id,
            "user_id": self.user_id,
            "device_name": self.device_name,
            "ip_address": self.ip_address,
            "login_at": self.login_at.isoformat(),
            "last_active_at": self.last_active_at.isoformat(),
            "is_current": self.is_current,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Device":
        """Deserialize from dictionary."""
        return cls(
            device_id=data["device_id"],
            user_id=data["user_id"],
            device_name=data["device_name"],
            ip_address=data["ip_address"],
            login_at=datetime.fromisoformat(data["login_at"]),
            last_active_at=datetime.fromisoformat(data["last_active_at"]),
            is_current=data.get("is_current", False),
        )
