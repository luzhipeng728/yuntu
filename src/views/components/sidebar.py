"""Sidebar navigation component."""

from typing import Any, Dict, List, Optional

from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import (
    QLabel,
    QPushButton,
    QScrollArea,
    QVBoxLayout,
    QWidget,
)


class SidebarItem(QPushButton):
    """Single sidebar navigation item."""

    def __init__(self, icon: str, text: str, route: str, parent: Optional[QWidget] = None) -> None:
        """
        Initialize sidebar item.

        Args:
            icon: Icon text or emoji.
            text: Item text.
            route: Navigation route.
            parent: Parent widget.
        """
        super().__init__(parent)

        self.route = route
        self.setText(f"{icon}  {text}")
        self.setObjectName("sidebarItem")
        self.setCheckable(True)

        # Align left
        self.setStyleSheet("text-align: left; padding-left: 16px;")


class Sidebar(QWidget):
    """
    Sidebar navigation component.

    Features:
    - Navigation items
    - Active item highlighting
    - Collapsible sections
    - User profile section
    """

    # Signals
    itemClicked = pyqtSignal(str)  # route

    def __init__(
        self,
        items: Optional[List[Dict[str, Any]]] = None,
        width: int = 200,
        parent: Optional[QWidget] = None,
    ) -> None:
        """
        Initialize sidebar.

        Args:
            items: Navigation items.
                Each dict should have: icon, text, route
            width: Sidebar width.
            parent: Parent widget.
        """
        super().__init__(parent)

        self.items_data = items or []
        self.sidebar_width = width
        self.nav_items: List[SidebarItem] = []
        self.active_item: Optional[SidebarItem] = None

        self.setObjectName("sidebar")
        self.setFixedWidth(width)

        self._init_ui()

    def _init_ui(self) -> None:
        """Initialize UI components."""
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Logo/Brand
        logo_label = QLabel("盛世云图")
        logo_label.setObjectName("sidebarLogo")
        logo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        logo_label.setFixedHeight(60)
        main_layout.addWidget(logo_label)

        # Scroll area for navigation items
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)

        nav_widget = QWidget()
        self.nav_layout = QVBoxLayout(nav_widget)
        self.nav_layout.setContentsMargins(0, 0, 0, 0)
        self.nav_layout.setSpacing(4)

        # Add navigation items
        for item_data in self.items_data:
            self.add_item(
                icon=item_data["icon"],
                text=item_data["text"],
                route=item_data["route"],
            )

        self.nav_layout.addStretch()

        scroll_area.setWidget(nav_widget)
        main_layout.addWidget(scroll_area)

        # User profile section (bottom)
        self.profile_widget = QWidget()
        self.profile_widget.setObjectName("sidebarProfile")
        profile_layout = QVBoxLayout(self.profile_widget)

        self.profile_label = QLabel("未登录")
        self.profile_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        profile_layout.addWidget(self.profile_label)

        main_layout.addWidget(self.profile_widget)

    def add_item(self, icon: str, text: str, route: str) -> SidebarItem:
        """
        Add navigation item.

        Args:
            icon: Icon text or emoji.
            text: Item text.
            route: Navigation route.

        Returns:
            Created sidebar item.
        """
        item = SidebarItem(icon, text, route, self)
        item.clicked.connect(lambda: self._on_item_clicked(item))

        self.nav_items.append(item)
        self.nav_layout.insertWidget(self.nav_layout.count() - 1, item)

        return item

    def set_active_route(self, route: str) -> None:
        """
        Set active navigation item by route.

        Args:
            route: Route to activate.
        """
        for item in self.nav_items:
            if item.route == route:
                self._set_active_item(item)
                break

    def set_profile(self, name: str, avatar_url: Optional[str] = None) -> None:
        """
        Set user profile info.

        Args:
            name: User name.
            avatar_url: Avatar URL (optional).
        """
        self.profile_label.setText(name)

    def clear_profile(self) -> None:
        """Clear user profile."""
        self.profile_label.setText("未登录")

    def _on_item_clicked(self, item: SidebarItem) -> None:
        """Handle item click."""
        self._set_active_item(item)
        self.itemClicked.emit(item.route)

    def _set_active_item(self, item: SidebarItem) -> None:
        """Set active item."""
        # Deactivate previous
        if self.active_item:
            self.active_item.setChecked(False)

        # Activate new
        item.setChecked(True)
        self.active_item = item
