"""Main application window with navigation."""

from typing import Optional

from PyQt6.QtWidgets import QHBoxLayout, QStackedWidget, QVBoxLayout, QWidget

from src.router.router import Router
from src.utils.constants import NavigationPaths
from src.views.base_view import BaseView
from src.views.components.sidebar import Sidebar


class MainWindow(BaseView):
    """
    Main application window.

    Features:
    - Sidebar navigation
    - Content area with router
    - User profile display
    """

    def __init__(self, router: Router, parent: Optional[QWidget] = None) -> None:
        """
        Initialize main window.

        Args:
            router: Application router instance.
            parent: Parent widget.
        """
        self.router = router
        super().__init__(parent)

    def on_init(self) -> None:
        """Initialize main window UI."""
        self.setObjectName("mainWindow")

        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Sidebar
        nav_items = [
            {"icon": "🏠", "text": "首页", "route": NavigationPaths.MAIN},
            {"icon": "📋", "text": "渲染任务", "route": NavigationPaths.RENDER_JOBS},
            {"icon": "📊", "text": "数据分析", "route": NavigationPaths.ANALYSIS},
            {"icon": "📤", "text": "我的上传", "route": NavigationPaths.MY_UPLOADS},
            {"icon": "📥", "text": "我的下载", "route": NavigationPaths.MY_DOWNLOADS},
            {"icon": "👤", "text": "账号管理", "route": NavigationPaths.ACCOUNT},
            {"icon": "⚙️", "text": "设置", "route": NavigationPaths.SETTINGS},
        ]

        self.sidebar = Sidebar(items=nav_items, width=200)
        self.sidebar.itemClicked.connect(self._on_nav_item_clicked)
        main_layout.addWidget(self.sidebar)

        # Content area
        self.content_stack = QStackedWidget()
        self.content_stack.setObjectName("contentArea")
        main_layout.addWidget(self.content_stack, 1)

    def set_central_view(self, view: QWidget) -> None:
        """
        Set central content view.

        Args:
            view: View widget to display.
        """
        # Remove previous views
        while self.content_stack.count() > 0:
            widget = self.content_stack.widget(0)
            self.content_stack.removeWidget(widget)

        # Add new view
        self.content_stack.addWidget(view)
        self.content_stack.setCurrentWidget(view)

    def set_active_route(self, route: str) -> None:
        """
        Set active navigation route.

        Args:
            route: Route path.
        """
        self.sidebar.set_active_route(route)

    def set_user_profile(self, name: str, avatar_url: Optional[str] = None) -> None:
        """
        Set user profile in sidebar.

        Args:
            name: User name.
            avatar_url: Avatar URL.
        """
        self.sidebar.set_profile(name, avatar_url)

    def _on_nav_item_clicked(self, route: str) -> None:
        """
        Handle navigation item click.

        Args:
            route: Route path.
        """
        self.router.navigate(route)
