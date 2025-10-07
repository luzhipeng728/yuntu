"""Icon helper utility for loading SVG icons."""

import os
from pathlib import Path

from PyQt6.QtCore import QSize, Qt
from PyQt6.QtGui import QIcon, QPixmap
from PyQt6.QtSvg import QSvgRenderer
from PyQt6.QtWidgets import QLabel


class IconHelper:
    """Helper class for loading and managing SVG icons."""

    _icons_path = Path(__file__).parent.parent.parent / "resources" / "icons"

    @classmethod
    def get_icon(cls, icon_name: str, size: int = 24, color: str | None = None) -> QIcon:
        """
        Load an SVG icon and return as QIcon.

        Args:
            icon_name: Name of the icon file (without .svg extension)
            size: Size of the icon in pixels
            color: Optional color to apply to the icon (CSS color format)

        Returns:
            QIcon object
        """
        svg_path = cls._icons_path / f"{icon_name}.svg"

        if not svg_path.exists():
            # Return empty icon if file not found
            return QIcon()

        # Read SVG content
        with open(svg_path, "r") as f:
            svg_content = f.read()

        # Replace currentColor with specified color if provided
        if color:
            svg_content = svg_content.replace('stroke="currentColor"', f'stroke="{color}"')
            svg_content = svg_content.replace('fill="currentColor"', f'fill="{color}"')

        # Render SVG to pixmap
        renderer = QSvgRenderer()
        renderer.load(svg_content.encode())

        pixmap = QPixmap(QSize(size, size))
        pixmap.fill(Qt.GlobalColor.transparent)

        from PyQt6.QtGui import QPainter

        painter = QPainter(pixmap)
        renderer.render(painter)
        painter.end()

        return QIcon(pixmap)

    @classmethod
    def get_label(cls, icon_name: str, size: int = 24, color: str | None = None) -> QLabel:
        """
        Create a QLabel with an SVG icon.

        Args:
            icon_name: Name of the icon file (without .svg extension)
            size: Size of the icon in pixels
            color: Optional color to apply to the icon

        Returns:
            QLabel containing the icon
        """
        label = QLabel()
        icon = cls.get_icon(icon_name, size, color)
        pixmap = icon.pixmap(QSize(size, size))
        label.setPixmap(pixmap)
        label.setFixedSize(size, size)
        return label

    @classmethod
    def get_pixmap(cls, icon_name: str, size: int = 24, color: str | None = None) -> QPixmap:
        """
        Load an SVG icon and return as QPixmap.

        Args:
            icon_name: Name of the icon file (without .svg extension)
            size: Size of the icon in pixels
            color: Optional color to apply to the icon

        Returns:
            QPixmap object
        """
        icon = cls.get_icon(icon_name, size, color)
        return icon.pixmap(QSize(size, size))
