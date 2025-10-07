"""Empty state component for displaying when no data is available."""

from typing import Optional

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QLabel, QVBoxLayout, QWidget


class EmptyState(QWidget):
    """
    Empty state display component.

    Features:
    - Icon display
    - Custom message
    - Centered layout
    """

    def __init__(
        self,
        icon: str = "📂",
        message: str = "暂无数据",
        parent: Optional[QWidget] = None,
    ) -> None:
        """
        Initialize empty state.

        Args:
            icon: Icon to display (emoji or text)
            message: Message to display
            parent: Parent widget
        """
        super().__init__(parent)
        self.icon_text = icon
        self.message_text = message

        self._setup_ui()

    def _setup_ui(self) -> None:
        """Setup UI components."""
        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.setSpacing(20)

        # Icon
        icon_label = QLabel(self.icon_text)
        icon_label.setObjectName("emptyStateIcon")
        icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        icon_label.setStyleSheet("""
            QLabel {
                font-size: 64px;
                color: #505050;
            }
        """)
        layout.addWidget(icon_label)

        # Message
        message_label = QLabel(self.message_text)
        message_label.setObjectName("emptyStateMessage")
        message_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        message_label.setStyleSheet("""
            QLabel {
                font-size: 14px;
                color: #808080;
            }
        """)
        layout.addWidget(message_label)
