"""Transaction-related data models."""

from dataclasses import dataclass, field
from datetime import datetime
from decimal import Decimal
from enum import Enum
from typing import Any, Dict, List, Optional

from src.models.base_model import BaseModel


class TransactionType(Enum):
    """Transaction type."""

    RECHARGE = "recharge"  # 充值
    CONSUMPTION = "consumption"  # 消费
    REFUND = "refund"  # 退款
    TRANSFER = "transfer"  # 转账
    BONUS = "bonus"  # 赠送


class TransactionStatus(Enum):
    """Transaction status."""

    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


class PaymentMethod(Enum):
    """Payment method."""

    WECHAT = "wechat"
    ALIPAY = "alipay"
    BANK_CARD = "bank_card"
    BALANCE = "balance"
    OTHER = "other"


@dataclass
class Transaction(BaseModel):
    """Transaction model for financial records."""

    transaction_id: str
    user_id: str
    type: TransactionType
    status: TransactionStatus
    amount: Decimal
    balance_before: Decimal
    balance_after: Decimal
    payment_method: Optional[PaymentMethod] = None
    related_job_id: Optional[str] = None
    description: str = ""
    trade_no: Optional[str] = None  # External payment trade number
    error_message: Optional[str] = None
    created_at: datetime = field(default_factory=datetime.now)
    completed_at: Optional[datetime] = None

    def __post_init__(self) -> None:
        """Initialize BaseModel."""
        BaseModel.__init__(self)

    def validate(self) -> List[str]:
        """Validate transaction data."""
        errors = []

        if self.amount <= 0:
            errors.append("交易金额必须大于0")

        if self.balance_before < 0:
            errors.append("交易前余额不能为负数")

        if self.balance_after < 0:
            errors.append("交易后余额不能为负数")

        # Validate balance calculation
        if self.type == TransactionType.RECHARGE or self.type == TransactionType.BONUS:
            expected_balance = self.balance_before + self.amount
            if self.balance_after != expected_balance:
                errors.append("充值/赠送后余额计算不正确")
        elif self.type == TransactionType.CONSUMPTION:
            expected_balance = self.balance_before - self.amount
            if self.balance_after != expected_balance:
                errors.append("消费后余额计算不正确")
        elif self.type == TransactionType.REFUND:
            expected_balance = self.balance_before + self.amount
            if self.balance_after != expected_balance:
                errors.append("退款后余额计算不正确")

        if len(self.description) > 200:
            errors.append("交易描述长度不能超过200字符")

        return errors

    def can_transition_to(self, new_status: TransactionStatus) -> bool:
        """Check if status transition is allowed."""
        allowed_transitions = {
            TransactionStatus.PENDING: [
                TransactionStatus.PROCESSING,
                TransactionStatus.CANCELLED,
            ],
            TransactionStatus.PROCESSING: [
                TransactionStatus.COMPLETED,
                TransactionStatus.FAILED,
            ],
            TransactionStatus.COMPLETED: [],
            TransactionStatus.FAILED: [],
            TransactionStatus.CANCELLED: [],
        }

        return new_status in allowed_transitions.get(self.status, [])

    def update_status(self, new_status: TransactionStatus) -> None:
        """Update status with validation."""
        if not self.can_transition_to(new_status):
            raise ValueError(f"Cannot transition from {self.status} to {new_status}")

        self.status = new_status
        if new_status == TransactionStatus.COMPLETED:
            self.completed_at = datetime.now()
        self.notify_change()

    def to_dict(self) -> Dict[str, Any]:
        """Serialize to dictionary."""
        return {
            "transaction_id": self.transaction_id,
            "user_id": self.user_id,
            "type": self.type.value,
            "status": self.status.value,
            "amount": str(self.amount),
            "balance_before": str(self.balance_before),
            "balance_after": str(self.balance_after),
            "payment_method": self.payment_method.value if self.payment_method else None,
            "related_job_id": self.related_job_id,
            "description": self.description,
            "trade_no": self.trade_no,
            "error_message": self.error_message,
            "created_at": self.created_at.isoformat(),
            "completed_at": self.completed_at.isoformat() if self.completed_at else None,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Transaction":
        """Deserialize from dictionary."""
        return cls(
            transaction_id=data["transaction_id"],
            user_id=data["user_id"],
            type=TransactionType(data["type"]),
            status=TransactionStatus(data["status"]),
            amount=Decimal(data["amount"]),
            balance_before=Decimal(data["balance_before"]),
            balance_after=Decimal(data["balance_after"]),
            payment_method=PaymentMethod(data["payment_method"])
            if data.get("payment_method")
            else None,
            related_job_id=data.get("related_job_id"),
            description=data.get("description", ""),
            trade_no=data.get("trade_no"),
            error_message=data.get("error_message"),
            created_at=datetime.fromisoformat(data["created_at"]),
            completed_at=datetime.fromisoformat(data["completed_at"])
            if data.get("completed_at")
            else None,
        )
