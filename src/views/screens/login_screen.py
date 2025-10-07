"""Login screen for user authentication."""

from typing import Optional

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from src.views.base_view import BaseView


class LoginScreen(BaseView):
    """
    Login screen with phone and WeChat login options.

    Features:
    - Phone number + SMS code login
    - WeChat QR code login
    - Auto-login option
    """

    def __init__(self, parent: Optional[QWidget] = None) -> None:
        """
        Initialize login screen.

        Args:
            parent: Parent widget.
        """
        super().__init__(parent)

    def on_init(self) -> None:
        """Initialize screen UI."""
        self.setObjectName("loginScreen")

        main_layout = QHBoxLayout(self)

        # Left side - Branding
        left_widget = QWidget()
        left_widget.setObjectName("loginBranding")
        left_layout = QVBoxLayout(left_widget)
        left_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        brand_label = QLabel("盛世云图")
        brand_label.setObjectName("brandLogo")
        left_layout.addWidget(brand_label)

        tagline_label = QLabel("云端渲染，高效便捷")
        tagline_label.setObjectName("brandTagline")
        left_layout.addWidget(tagline_label)

        main_layout.addWidget(left_widget, 1)

        # Right side - Login form
        right_widget = QWidget()
        right_widget.setObjectName("loginForm")
        right_layout = QVBoxLayout(right_widget)
        right_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Title
        title_label = QLabel("欢迎登录")
        title_label.setObjectName("loginTitle")
        right_layout.addWidget(title_label, alignment=Qt.AlignmentFlag.AlignCenter)

        # Phone input
        self.phone_input = QLineEdit()
        self.phone_input.setPlaceholderText("请输入手机号")
        self.phone_input.setObjectName("phoneInput")
        right_layout.addWidget(self.phone_input)

        # SMS code input and button
        code_layout = QHBoxLayout()
        self.code_input = QLineEdit()
        self.code_input.setPlaceholderText("请输入验证码")
        self.code_input.setObjectName("codeInput")
        code_layout.addWidget(self.code_input)

        self.send_code_btn = QPushButton("发送验证码")
        self.send_code_btn.setObjectName("sendCodeButton")
        self.send_code_btn.clicked.connect(self._on_send_code)
        code_layout.addWidget(self.send_code_btn)

        right_layout.addLayout(code_layout)

        # Login button
        self.login_btn = QPushButton("登录")
        self.login_btn.setObjectName("loginButton")
        self.login_btn.clicked.connect(self._on_login)
        right_layout.addWidget(self.login_btn)

        # Divider
        divider_layout = QHBoxLayout()
        divider_layout.addWidget(QLabel("─────"))
        divider_layout.addWidget(QLabel("或"))
        divider_layout.addWidget(QLabel("─────"))
        right_layout.addLayout(divider_layout)

        # WeChat login
        self.wechat_btn = QPushButton("微信登录")
        self.wechat_btn.setObjectName("wechatButton")
        self.wechat_btn.clicked.connect(self._on_wechat_login)
        right_layout.addWidget(self.wechat_btn)

        main_layout.addWidget(right_widget, 1)

    def _on_send_code(self) -> None:
        """Handle send SMS code."""
        phone = self.phone_input.text().strip()

        if not phone:
            self._show_error("请输入手机号")
            return

        # Validate phone number
        import re

        if not re.match(r"^1[3-9]\d{9}$", phone):
            self._show_error("手机号格式不正确")
            return

        # TODO: Call controller to send SMS code
        self._show_success("验证码已发送")

        # Disable button temporarily
        self.send_code_btn.setEnabled(False)
        self.send_code_btn.setText("60秒后重发")

    def _on_login(self) -> None:
        """Handle phone login."""
        phone = self.phone_input.text().strip()
        code = self.code_input.text().strip()

        if not phone:
            self._show_error("请输入手机号")
            return

        if not code:
            self._show_error("请输入验证码")
            return

        # TODO: Call controller to login
        self._show_loading("登录中...")

    def _on_wechat_login(self) -> None:
        """Handle WeChat login."""
        # TODO: Show WeChat QR code dialog
        self._show_info("微信登录功能开发中")

    def _show_error(self, message: str) -> None:
        """Show error message."""
        # TODO: Show error toast/notification
        print(f"Error: {message}")

    def _show_success(self, message: str) -> None:
        """Show success message."""
        # TODO: Show success toast/notification
        print(f"Success: {message}")

    def _show_info(self, message: str) -> None:
        """Show info message."""
        # TODO: Show info toast/notification
        print(f"Info: {message}")

    def _show_loading(self, message: str) -> None:
        """Show loading state."""
        self.set_loading(True)
        # TODO: Show loading overlay
        print(f"Loading: {message}")
