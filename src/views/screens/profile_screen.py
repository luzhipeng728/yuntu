"""User profile screen."""

from typing import Optional

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QVBoxLayout,
    QWidget,
    QFrame,
    QGridLayout,
)

from src.views.base_view import BaseView


class ProfileScreen(BaseView):
    """
    User profile screen.

    Features:
    - User avatar and basic info
    - Account details
    - Statistics
    """

    def on_init(self) -> None:
        """Initialize profile screen."""
        self.setObjectName("profileScreen")

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(40, 40, 40, 40)
        main_layout.setSpacing(30)

        # Header
        header_layout = QHBoxLayout()

        # Avatar
        avatar = QLabel("D")
        avatar.setStyleSheet("""
            background-color: #00d4aa;
            color: white;
            border-radius: 50px;
            font-size: 36px;
            font-weight: bold;
        """)
        avatar.setAlignment(Qt.AlignmentFlag.AlignCenter)
        avatar.setFixedSize(100, 100)
        header_layout.addWidget(avatar)

        # User info
        info_layout = QVBoxLayout()
        info_layout.setSpacing(5)

        name_label = QLabel("Daniu6688")
        name_label.setStyleSheet("font-size: 24px; font-weight: bold; color: #e0e0e0;")
        info_layout.addWidget(name_label)

        user_id = QLabel("用户ID: 123456789")
        user_id.setStyleSheet("font-size: 14px; color: #888;")
        info_layout.addWidget(user_id)

        member_since = QLabel("注册时间: 2024-01-01")
        member_since.setStyleSheet("font-size: 14px; color: #888;")
        info_layout.addWidget(member_since)

        header_layout.addLayout(info_layout)
        header_layout.addStretch()

        main_layout.addLayout(header_layout)

        # Divider
        divider = QFrame()
        divider.setFrameShape(QFrame.Shape.HLine)
        divider.setStyleSheet("background-color: #3a3a3a;")
        main_layout.addWidget(divider)

        # Account details
        details_title = QLabel("账户信息")
        details_title.setStyleSheet("font-size: 18px; font-weight: bold; color: #e0e0e0;")
        main_layout.addWidget(details_title)

        details_grid = QGridLayout()
        details_grid.setSpacing(20)

        details = [
            ("账户类型", "个人账户"),
            ("认证状态", "未认证"),
            ("手机号码", "138****8888"),
            ("邮箱地址", "user@example.com"),
            ("公司名称", "未填写"),
            ("所在地区", "中国 · 北京"),
        ]

        for i, (key, value) in enumerate(details):
            row = i // 2
            col = (i % 2) * 2

            key_label = QLabel(key)
            key_label.setStyleSheet("font-size: 14px; color: #888;")
            details_grid.addWidget(key_label, row, col)

            value_label = QLabel(value)
            value_label.setStyleSheet("font-size: 14px; color: #e0e0e0;")
            details_grid.addWidget(value_label, row, col + 1)

        main_layout.addLayout(details_grid)

        # 添加更多个人信息
        divider2 = QFrame()
        divider2.setFrameShape(QFrame.Shape.HLine)
        divider2.setStyleSheet("background-color: #3a3a3a;")
        main_layout.addWidget(divider2)

        stats_title = QLabel("使用统计")
        stats_title.setStyleSheet("font-size: 18px; font-weight: bold; color: #e0e0e0;")
        main_layout.addWidget(stats_title)

        stats_grid = QGridLayout()
        stats_grid.setSpacing(20)

        stats = [
            ("累计作业数", "156 个"),
            ("本月作业数", "23 个"),
            ("总渲染帧数", "45,678 帧"),
            ("总渲染时长", "1,234 小时"),
            ("平均渲染时长", "27 分钟/帧"),
            ("成功率", "98.5%"),
        ]

        for i, (key, value) in enumerate(stats):
            row = i // 2
            col = (i % 2) * 2

            key_label = QLabel(key)
            key_label.setStyleSheet("font-size: 14px; color: #888;")
            stats_grid.addWidget(key_label, row, col)

            value_label = QLabel(value)
            value_label.setStyleSheet("font-size: 14px; color: #00d4aa; font-weight: bold;")
            stats_grid.addWidget(value_label, row, col + 1)

        main_layout.addLayout(stats_grid)

        main_layout.addStretch()
