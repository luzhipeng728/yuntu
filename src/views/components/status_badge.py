"""Status badge component for displaying status indicators."""

from typing import Optional

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QHBoxLayout, QLabel, QWidget

from src.utils.constants import StatusColors


class StatusBadge(QWidget):
    """
    Reusable status badge component.

    Features:
    - Colored indicator dot
    - Status text
    - Predefined status styles
    - Custom colors
    """

    def __init__(
        self,
        status: str = "",
        status_type: str = "default",
        show_dot: bool = True,
        parent: Optional[QWidget] = None,
    ) -> None:
        """
        Initialize status badge.

        Args:
            status: Status text.
            status_type: Status type for color coding.
            show_dot: Show status indicator dot.
            parent: Parent widget.
        """
        super().__init__(parent)

        self.status_text = status
        self.status_type = status_type
        self.show_dot = show_dot

        self._init_ui()
        self._update_style()

    def _init_ui(self) -> None:
        """Initialize UI components."""
        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(6)

        # Status dot
        if self.show_dot:
            self.dot = QLabel("●")
            self.dot.setObjectName("statusDot")
            layout.addWidget(self.dot)

        # Status text
        self.label = QLabel(self.status_text)
        self.label.setObjectName("statusLabel")
        layout.addWidget(self.label)

        # Set size policy
        self.setSizePolicy(
            self.sizePolicy().horizontalPolicy(),
            self.sizePolicy().verticalPolicy(),
        )

    def set_status(self, status: str, status_type: Optional[str] = None) -> None:
        """
        Set status text and type.

        Args:
            status: Status text.
            status_type: Status type (optional).
        """
        self.status_text = status
        self.label.setText(status)

        if status_type is not None:
            self.status_type = status_type
            self._update_style()

    def set_type(self, status_type: str) -> None:
        """
        Set status type.

        Args:
            status_type: Status type.
        """
        self.status_type = status_type
        self._update_style()

    def set_color(self, color: str) -> None:
        """
        Set custom color.

        Args:
            color: Color hex code or name.
        """
        if self.show_dot:
            self.dot.setStyleSheet(f"color: {color};")
        self.label.setStyleSheet(f"color: {color};")

    def _update_style(self) -> None:
        """Update style based on status type."""
        color_map = {
            "queued": StatusColors.QUEUED,
            "uploading": StatusColors.UPLOADING,
            "rendering": StatusColors.RENDERING,
            "paused": StatusColors.PAUSED,
            "completed": StatusColors.COMPLETED,
            "failed": StatusColors.FAILED,
            "cancelled": StatusColors.CANCELLED,
            "pending": StatusColors.PENDING,
            "in_progress": StatusColors.IN_PROGRESS,
            "success": StatusColors.SUCCESS,
            "error": StatusColors.ERROR,
            "default": "#808080",
        }

        color = color_map.get(self.status_type, StatusColors.PENDING)
        self.set_color(color)

    def get_status(self) -> str:
        """
        Get current status text.

        Returns:
            Status text.
        """
        return self.status_text

    def get_type(self) -> str:
        """
        Get current status type.

        Returns:
            Status type.
        """
        return self.status_type
