"""Top bar with GPU selector, user info, and action buttons."""

from typing import Optional

from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import (
    QComboBox,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QWidget,
    QMenu,
)
from PyQt6.QtGui import QAction, QCursor

from src.utils.icon_helper import IconHelper


class TopBar(QWidget):
    """
    Top navigation bar.

    Features:
    - GPU zone selector
    - User profile
    - Quick action buttons
    - Notifications
    """

    # Signals
    settings_clicked = pyqtSignal()
    profile_clicked = pyqtSignal()
    balance_clicked = pyqtSignal()
    sub_account_clicked = pyqtSignal()
    verification_clicked = pyqtSignal()
    security_clicked = pyqtSignal()
    logout_clicked = pyqtSignal()
    first_charge_clicked = pyqtSignal()
    customer_service_clicked = pyqtSignal()
    notifications_clicked = pyqtSignal()

    def __init__(self, parent: Optional[QWidget] = None) -> None:
        """Initialize top bar."""
        super().__init__(parent)
        self.setObjectName("topBar")
        self.setFixedHeight(60)

        self._setup_ui()

    def _setup_ui(self) -> None:
        """Setup top bar UI."""
        layout = QHBoxLayout(self)
        layout.setContentsMargins(20, 0, 20, 0)
        layout.setSpacing(20)

        # GPU Zone Selector
        gpu_label = QLabel("🟢")
        gpu_label.setStyleSheet("font-size: 16px;")
        layout.addWidget(gpu_label)

        self.gpu_selector = QComboBox()
        self.gpu_selector.addItems(["GPU 1 区", "GPU 2 区", "GPU 3 区"])
        self.gpu_selector.setObjectName("gpuSelector")
        self.gpu_selector.setFixedWidth(200)
        layout.addWidget(self.gpu_selector)

        layout.addStretch()

        # User Profile with dropdown
        self.user_container = QWidget()
        self.user_container.setObjectName("userProfile")
        self.user_container.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        user_btn_layout = QHBoxLayout(self.user_container)
        user_btn_layout.setContentsMargins(10, 0, 10, 0)
        user_btn_layout.setSpacing(8)

        user_avatar = QLabel("D")
        user_avatar.setObjectName("userAvatar")
        user_avatar.setAlignment(Qt.AlignmentFlag.AlignCenter)
        user_avatar.setFixedSize(32, 32)
        user_btn_layout.addWidget(user_avatar)

        self.user_name = QLabel("Daniu6688")
        self.user_name.setObjectName("userName")
        user_btn_layout.addWidget(self.user_name)

        dropdown_icon = QLabel("▼")
        dropdown_icon.setStyleSheet("color: #808080; font-size: 10px;")
        user_btn_layout.addWidget(dropdown_icon)

        # Make the container clickable
        self.user_container.mousePressEvent = lambda e: self._show_user_menu()

        layout.addWidget(self.user_container)

        # First Charge Button
        first_charge_btn = QPushButton("首充专享")
        first_charge_btn.setObjectName("firstChargeButton")
        first_charge_btn.clicked.connect(self.first_charge_clicked.emit)
        layout.addWidget(first_charge_btn)

        # Online Service Button
        service_btn = QPushButton(" 在线客服")
        service_btn.setObjectName("serviceButton")
        service_btn.setIcon(IconHelper.get_icon("headset", 20, "#00d4aa"))
        service_btn.clicked.connect(self.customer_service_clicked.emit)
        layout.addWidget(service_btn)

        # Notification Button
        notification_btn = QPushButton()
        notification_btn.setObjectName("notificationButton")
        notification_btn.setIcon(IconHelper.get_icon("bell", 20, "#808080"))
        notification_btn.setFixedSize(40, 40)
        notification_btn.clicked.connect(self.notifications_clicked.emit)
        layout.addWidget(notification_btn)

        # Settings Button
        settings_btn = QPushButton()
        settings_btn.setObjectName("settingsButton")
        settings_btn.setIcon(IconHelper.get_icon("settings", 20, "#808080"))
        settings_btn.setFixedSize(40, 40)
        settings_btn.clicked.connect(self.settings_clicked.emit)
        layout.addWidget(settings_btn)

    def _show_user_menu(self) -> None:
        """Show user dropdown menu."""
        menu = QMenu(self)
        menu.setStyleSheet(
            """
            QMenu {
                background-color: #2a2a2a;
                border: 1px solid #3a3a3a;
                border-radius: 4px;
                padding: 5px 0;
            }
            QMenu::item {
                padding: 8px 30px 8px 15px;
                color: #e0e0e0;
            }
            QMenu::item:selected {
                background-color: #00d4aa;
                color: white;
            }
            QMenu::separator {
                height: 1px;
                background: #3a3a3a;
                margin: 5px 0;
            }
            """
        )

        # Personal Profile
        profile_action = QAction("👤 个人资料", self)
        profile_action.triggered.connect(self.profile_clicked.emit)
        menu.addAction(profile_action)

        # Balance
        balance_action = QAction("💰 费用", self)
        balance_action.triggered.connect(self.balance_clicked.emit)
        menu.addAction(balance_action)

        # Sub Accounts
        sub_account_action = QAction("👥 子账号管理", self)
        sub_account_action.triggered.connect(self.sub_account_clicked.emit)
        menu.addAction(sub_account_action)

        # Verification
        verification_action = QAction("🆔 实名认证", self)
        verification_action.triggered.connect(self.verification_clicked.emit)
        menu.addAction(verification_action)

        # Security Settings
        security_action = QAction("🔒 安全设置", self)
        security_action.triggered.connect(self.security_clicked.emit)
        menu.addAction(security_action)

        menu.addSeparator()

        # Logout
        logout_action = QAction("🚪 退出登录", self)
        logout_action.triggered.connect(self.logout_clicked.emit)
        menu.addAction(logout_action)

        # Show menu below the user container
        menu.exec(self.user_container.mapToGlobal(self.user_container.rect().bottomLeft()))

    def set_user_name(self, name: str) -> None:
        """Set user display name."""
        self.user_name.setText(name)
