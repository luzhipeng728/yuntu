"""Status indicator with colored dot and text."""

from typing import Optional

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QHBoxLayout, QLabel, QWidget


class StatusIndicator(QWidget):
    """
    Status indicator with colored dot and text.

    Matches the exact style from screenshots.
    """

    STATUS_COLORS = {
        "停止": "#ffa500",  # Orange
        "停止(欠卷)": "#ffa500",
        "测试完成": "#4a9eff",  # Blue
        "已完成": "#00d4aa",  # Green/Teal
        "渲染中": "#00d4aa",
        "排队中": "#808080",  # Gray
    }

    def __init__(self, status: str, parent: Optional[QWidget] = None) -> None:
        """
        Initialize status indicator.

        Args:
            status: Status text
            parent: Parent widget
        """
        super().__init__(parent)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(8)

        # Colored dot
        color = self.STATUS_COLORS.get(status, "#808080")
        dot = QLabel("●")
        dot.setStyleSheet(f"color: {color}; font-size: 12px;")
        layout.addWidget(dot)

        # Status text
        text = QLabel(status)
        text.setStyleSheet(f"color: {color}; font-size: 13px;")
        layout.addWidget(text)

        layout.addStretch()
