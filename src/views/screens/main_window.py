"""Main application window with new layout."""

from typing import Optional

from PyQt6.QtWidgets import QHBoxLayout, QStackedWidget, QVBoxLayout, QWidget

from src.router.router import Router
from src.views.base_view import BaseView
from src.views.components.icon_sidebar import IconSidebar
from src.views.components.top_bar import TopBar
from src.views.components.warning_banner import WarningBanner
from src.views.dialogs.settings_dialog import SettingsDialog


class MainWindow(BaseView):
    """
    Main application window with new layout matching screenshots.

    Layout:
    - Left: Icon sidebar (80px wide)
    - Right: Main content area
      - Top bar (GPU, user, actions)
      - Warning banner
      - Content stack (tabs + content)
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

        # Main horizontal layout
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Left icon sidebar
        self.icon_sidebar = IconSidebar()
        self.icon_sidebar.itemClicked.connect(self._on_sidebar_clicked)
        main_layout.addWidget(self.icon_sidebar)

        # Right content area
        content_widget = QWidget()
        content_widget.setObjectName("contentArea")
        content_layout = QVBoxLayout(content_widget)
        content_layout.setContentsMargins(0, 0, 0, 0)
        content_layout.setSpacing(0)

        # Top bar
        self.top_bar = TopBar()
        self.top_bar.settings_clicked.connect(self._show_settings)
        self.top_bar.profile_clicked.connect(self._show_profile)
        self.top_bar.balance_clicked.connect(self._show_balance)
        self.top_bar.sub_account_clicked.connect(self._show_sub_accounts)
        self.top_bar.verification_clicked.connect(self._show_verification)
        self.top_bar.security_clicked.connect(self._show_security)
        self.top_bar.logout_clicked.connect(self._logout)
        self.top_bar.first_charge_clicked.connect(self._show_first_charge)
        self.top_bar.customer_service_clicked.connect(self._show_customer_service)
        self.top_bar.notifications_clicked.connect(self._show_notifications)
        content_layout.addWidget(self.top_bar)

        # Warning banner
        self.warning_banner = WarningBanner(
            "为了响应国家的相关法规以及保护您的账户安全，请先完成实名认证"
        )
        content_layout.addWidget(self.warning_banner)

        # Content stack (for router views)
        self.content_stack = QStackedWidget()
        self.content_stack.setObjectName("contentStack")
        content_layout.addWidget(self.content_stack, 1)

        main_layout.addWidget(content_widget, 1)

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
        self.icon_sidebar.set_active_route(route)

    def set_user_profile(self, name: str, avatar_url: Optional[str] = None) -> None:
        """
        Set user profile.

        Args:
            name: User name.
            avatar_url: Avatar URL (unused for now).
        """
        self.top_bar.set_user_name(name)

    def _on_sidebar_clicked(self, route: str) -> None:
        """
        Handle sidebar item click.

        Args:
            route: Route path.
        """
        self.router.navigate(route)

    def _show_settings(self) -> None:
        """Show settings dialog."""
        settings_dialog = SettingsDialog(self)
        settings_dialog.exec()

    def _show_profile(self) -> None:
        """Show profile page."""
        self.router.navigate("/profile")

    def _show_balance(self) -> None:
        """Show balance/billing page."""
        self.router.navigate("/balance")

    def _show_sub_accounts(self) -> None:
        """Show sub-accounts management."""
        self.router.navigate("/sub-accounts")

    def _show_verification(self) -> None:
        """Show real-name verification page."""
        self.router.navigate("/verification")

    def _show_security(self) -> None:
        """Show security settings."""
        self.router.navigate("/security")

    def _show_first_charge(self) -> None:
        """Show first charge promotion page."""
        self.router.navigate("/first-charge")

    def _show_customer_service(self) -> None:
        """Show customer service page."""
        self.router.navigate("/customer-service")

    def _show_notifications(self) -> None:
        """Show notifications page."""
        self.router.navigate("/notifications")

    def _logout(self) -> None:
        """Logout user."""
        from PyQt6.QtWidgets import QMessageBox, QApplication
        reply = QMessageBox.question(
            self,
            "退出登录",
            "确定要退出登录吗?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            print("User logged out")
            # In a real app, you would:
            # 1. Clear user session/token
            # 2. Show login window
            # 3. Close main window
            # For now, just close the application
            QApplication.quit()
