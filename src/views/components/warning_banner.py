"""Warning banner for notifications and alerts."""

from typing import Optional

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QHBoxLayout, QLabel, QWidget


class WarningBanner(QWidget):
    """
    Warning banner component.

    Displays important notifications at the top of the content area.
    """

    def __init__(self, message: str, parent: Optional[QWidget] = None) -> None:
        """
        Initialize warning banner.

        Args:
            message: Warning message to display
            parent: Parent widget
        """
        super().__init__(parent)
        self.setObjectName("warningBanner")
        self.setFixedHeight(50)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(20, 0, 20, 0)

        icon_label = QLabel("⚠️")
        icon_label.setStyleSheet("font-size: 20px;")
        layout.addWidget(icon_label)

        message_label = QLabel(message)
        message_label.setObjectName("warningMessage")
        layout.addWidget(message_label)

        layout.addStretch()
