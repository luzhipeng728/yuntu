"""Vertical icon sidebar for main navigation."""

from typing import Optional

from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import QLabel, QPushButton, QVBoxLayout, QWidget

from src.utils.icon_helper import IconHelper


class IconSidebar(QWidget):
    """
    Vertical icon sidebar.

    Features:
    - Compact icon-based navigation
    - Logo at top
    - Icon buttons with labels
    """

    itemClicked = pyqtSignal(str)  # Emits route path

    def __init__(self, parent: Optional[QWidget] = None) -> None:
        """Initialize icon sidebar."""
        super().__init__(parent)
        self.setObjectName("iconSidebar")
        self.setFixedWidth(80)

        self._setup_ui()

    def _setup_ui(self) -> None:
        """Setup sidebar UI."""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 20, 0, 20)
        layout.setSpacing(30)
        layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        # Logo
        logo = QLabel("🟢")
        logo.setObjectName("appLogo")
        logo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        logo.setStyleSheet("font-size: 32px;")
        layout.addWidget(logo)

        # Main navigation - only "渲染" icon
        render_btn = QPushButton("渲染")
        render_btn.setObjectName("iconNavButton")
        render_btn.setProperty("route", "/jobs")
        render_btn.setProperty("active", "true")
        render_btn.setIcon(IconHelper.get_icon("render", 24, "#00d4aa"))
        render_btn.clicked.connect(lambda: self.itemClicked.emit("/jobs"))
        render_btn.setStyleSheet("""
            QPushButton {
                background: transparent;
                border: none;
                color: #00d4aa;
                font-size: 12px;
                padding: 10px;
                text-align: center;
            }
        """)
        layout.addWidget(render_btn)

        layout.addStretch()

        # Bottom icons (non-clickable, just for display)
        bottom_icons = [
            ("📊", "chart"),
            ("🔲", "grid"),
            ("💬", "chat"),
            ("🔊", "sound"),
        ]

        self.buttons = [render_btn]
        for icon, icon_name in bottom_icons:
            btn = QPushButton()
            btn.setObjectName("bottomIconButton")
            btn.setIcon(IconHelper.get_icon(icon_name, 20, "#606060"))
            # Don't connect click events for these - they're just placeholders
            btn.setStyleSheet("""
                QPushButton {
                    background: transparent;
                    border: none;
                    color: #606060;
                    font-size: 20px;
                    padding: 8px;
                }
                QPushButton:hover {
                    color: #808080;
                }
            """)
            layout.addWidget(btn)

    def set_active_route(self, route: str) -> None:
        """Set active navigation item."""
        for btn in self.buttons:
            is_active = btn.property("route") == route
            btn.setProperty("active", is_active)
            btn.style().unpolish(btn)
            btn.style().polish(btn)
