"""Base model class providing common functionality for all data models."""

from abc import ABCMeta, abstractmethod
from typing import Any, Dict, List

from PyQt6.QtCore import QObject, pyqtSignal
from PyQt6.sip import wrappertype


# Create a metaclass that combines QObject's metaclass with ABC
class BaseModelMeta(wrappertype, ABCMeta):
    """Metaclass combining Qt's metaclass with ABC."""
    pass


class BaseModel(QObject, metaclass=BaseModelMeta):
    """
    Abstract base class for all data models.

    Provides:
    - Change notification via Qt signals
    - Validation framework
    - Serialization/deserialization
    """

    # Signal emitted when model data changes
    changed = pyqtSignal()

    def __init__(self) -> None:
        """Initialize the base model."""
        super().__init__()

    @abstractmethod
    def validate(self) -> List[str]:
        """
        Validate the model and return a list of validation errors.

        Returns:
            List of error messages. Empty list means valid.
        """
        pass

    def is_valid(self) -> bool:
        """
        Check if the model is valid.

        Returns:
            True if model has no validation errors, False otherwise.
        """
        return len(self.validate()) == 0

    def notify_change(self) -> None:
        """Emit the changed signal to notify observers of data changes."""
        self.changed.emit()

    @abstractmethod
    def to_dict(self) -> Dict[str, Any]:
        """
        Serialize the model to a dictionary.

        Returns:
            Dictionary representation of the model.
        """
        pass

    @classmethod
    @abstractmethod
    def from_dict(cls, data: Dict[str, Any]) -> "BaseModel":
        """
        Deserialize a model from a dictionary.

        Args:
            data: Dictionary containing model data.

        Returns:
            New instance of the model.
        """
        pass

    def __repr__(self) -> str:
        """Return string representation of the model."""
        return f"{self.__class__.__name__}({self.to_dict()})"
