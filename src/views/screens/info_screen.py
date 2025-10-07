"""Generic information screen for various pages."""

from typing import Optional

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QVBoxLayout,
    QWidget,
    QFrame,
)

from src.views.base_view import BaseView


class InfoScreen(BaseView):
    """
    Generic information screen.

    Used for:
    - First charge promotions
    - Customer service
    - Notifications
    - Sub-accounts management
    - Verification
    - Security settings
    """

    def __init__(self, title: str, content: str, icon: str = "ℹ️", parent: Optional[QWidget] = None):
        """Initialize info screen."""
        self.title_text = title
        self.content_text = content
        self.icon_text = icon
        super().__init__(parent)

    def on_init(self) -> None:
        """Initialize info screen."""
        self.setObjectName("infoScreen")

        # 使用滚动区域
        from PyQt6.QtWidgets import QScrollArea
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("""
            QScrollArea {
                border: none;
                background-color: transparent;
            }
        """)

        container = QWidget()
        main_layout = QVBoxLayout(container)
        main_layout.setContentsMargins(40, 40, 40, 40)
        main_layout.setSpacing(30)

        scroll.setWidget(container)

        page_layout = QVBoxLayout(self)
        page_layout.setContentsMargins(0, 0, 0, 0)
        page_layout.addWidget(scroll)

        # Header with icon
        header_layout = QHBoxLayout()

        icon = QLabel(self.icon_text)
        icon.setStyleSheet("""
            font-size: 48px;
            background-color: #2a2a2a;
            border-radius: 40px;
            padding: 20px;
        """)
        icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        icon.setFixedSize(80, 80)
        header_layout.addWidget(icon)

        title = QLabel(self.title_text)
        title.setStyleSheet("font-size: 28px; font-weight: bold; color: #e0e0e0;")
        header_layout.addWidget(title)
        header_layout.addStretch()

        main_layout.addLayout(header_layout)

        # Content card
        content_card = QFrame()
        content_card.setStyleSheet("""
            QFrame {
                background-color: #2a2a2a;
                border: 1px solid #3a3a3a;
                border-radius: 12px;
                padding: 30px;
            }
        """)

        content_layout = QVBoxLayout(content_card)

        # Parse and display content
        content_label = QLabel(self.content_text)
        content_label.setStyleSheet("font-size: 16px; color: #e0e0e0; line-height: 1.6;")
        content_label.setWordWrap(True)
        content_layout.addWidget(content_label)

        main_layout.addWidget(content_card)
        main_layout.addStretch()


class FirstChargeScreen(InfoScreen):
    """First charge promotion screen."""

    def __init__(self, parent: Optional[QWidget] = None):
        super().__init__(
            title="首充专享优惠",
            content="""
<h3 style="color: #00d4aa;">✨ 首次充值享受特别优惠！</h3>

<p style="margin-top: 20px;"><b>优惠内容：</b></p>
<ul style="line-height: 2;">
    <li>💰 充值 500元 赠送 100元</li>
    <li>💰 充值 1000元 赠送 250元</li>
    <li>💰 充值 2000元 赠送 600元</li>
</ul>

<p style="margin-top: 20px; color: #888;">活动说明：</p>
<ul style="line-height: 1.8; color: #888;">
    <li>首次充值用户专享，充值金额不设上限</li>
    <li>赠送金额将在充值成功后立即到账</li>
    <li>赠送金额可用于渲染消费，不可提现</li>
    <li>活动最终解释权归平台所有</li>
</ul>

<p style="margin-top: 30px; font-size: 18px; color: #00d4aa;">
    <b>立即充值，享受优惠！</b>
</p>
            """,
            icon="🎁"
        )


class CustomerServiceScreen(InfoScreen):
    """Customer service screen."""

    def __init__(self, parent: Optional[QWidget] = None):
        super().__init__(
            title="在线客服",
            content="""
<h3 style="color: #00d4aa;">💬 联系客服</h3>

<p style="margin-top: 20px;"><b>工作时间：</b> 9:00 - 22:00（全年无休）</p>

<p style="margin-top: 30px;"><b>联系方式：</b></p>
<ul style="line-height: 2.5;">
    <li><b>在线聊天：</b> 功能开发中...</li>
    <li><b>客服电话：</b> 400-xxx-xxxx</li>
    <li><b>客服邮箱：</b> support@example.com</li>
    <li><b>官方微信：</b> 扫码添加客服微信</li>
</ul>

<p style="margin-top: 30px; color: #888;"><b>常见问题：</b></p>
<ul style="line-height: 2; color: #888;">
    <li>渲染作业提交失败 → 检查网络连接和文件完整性</li>
    <li>下载速度慢 → 可在设置中调整下载线程数</li>
    <li>充值未到账 → 请联系客服并提供支付凭证</li>
</ul>
            """,
            icon="🎧"
        )


class NotificationScreen(InfoScreen):
    """Notification center screen."""

    def __init__(self, parent: Optional[QWidget] = None):
        super().__init__(
            title="通知中心",
            content="""
<h3 style="color: #888;">🔔 暂无新通知</h3>

<p style="margin-top: 30px;"><b>通知类型：</b></p>
<ul style="line-height: 2.5;">
    <li><b>作业完成提醒</b> - 渲染作业完成后实时通知</li>
    <li><b>系统公告</b> - 重要系统维护和更新通知</li>
    <li><b>账户变动</b> - 充值、消费等账户变动提醒</li>
    <li><b>优惠活动</b> - 最新优惠活动和促销信息</li>
</ul>

<p style="margin-top: 30px; color: #888;">
    通知设置可在 <b style="color: #00d4aa;">系统设置 → 通知设置</b> 中进行配置
</p>
            """,
            icon="🔔"
        )
