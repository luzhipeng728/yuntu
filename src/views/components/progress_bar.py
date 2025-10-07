"""Progress bar component matching screenshot style."""

from typing import Optional

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPainter, QColor
from PyQt6.QtWidgets import QWidget


class ProgressBar(QWidget):
    """
    Custom progress bar with green fill matching screenshot.
    """

    def __init__(self, progress: int, parent: Optional[QWidget] = None) -> None:
        """
        Initialize progress bar.

        Args:
            progress: Progress percentage (0-100)
            parent: Parent widget
        """
        super().__init__(parent)
        self.progress = max(0, min(100, progress))
        self.setFixedHeight(20)
        self.setMinimumWidth(80)

    def paintEvent(self, event) -> None:
        """Paint the progress bar."""
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        # Background (dark)
        painter.fillRect(self.rect(), QColor("#2a2a2a"))

        # Progress fill (green)
        if self.progress > 0:
            fill_width = int(self.width() * self.progress / 100)
            painter.fillRect(0, 0, fill_width, self.height(), QColor("#00d4aa"))

        # Text
        painter.setPen(QColor("#ffffff"))
        painter.drawText(
            self.rect(), Qt.AlignmentFlag.AlignCenter, f"{self.progress}%"
        )
