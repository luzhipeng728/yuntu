"""Balance and billing screen."""

from typing import Optional

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QWidget,
    QFrame,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
)

from src.views.base_view import BaseView


class BalanceScreen(BaseView):
    """
    Balance and billing screen.

    Features:
    - Current balance
    - Recharge options
    - Transaction history
    """

    def on_init(self) -> None:
        """Initialize balance screen."""
        self.setObjectName("balanceScreen")

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(40, 40, 40, 40)
        main_layout.setSpacing(30)

        # Title
        title = QLabel("费用管理")
        title.setStyleSheet("font-size: 24px; font-weight: bold; color: #e0e0e0;")
        main_layout.addWidget(title)

        # Balance card
        balance_card = QFrame()
        balance_card.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #00d4aa, stop:1 #00b894);
                border-radius: 12px;
                padding: 30px;
            }
        """)

        balance_layout = QVBoxLayout(balance_card)

        balance_label = QLabel("账户余额")
        balance_label.setStyleSheet("font-size: 16px; color: rgba(255,255,255,0.8);")
        balance_layout.addWidget(balance_label)

        amount = QLabel("¥ 1,234.56")
        amount.setStyleSheet("font-size: 36px; font-weight: bold; color: white;")
        balance_layout.addWidget(amount)

        recharge_btn = QPushButton("立即充值")
        recharge_btn.setStyleSheet("""
            QPushButton {
                background-color: white;
                color: #00d4aa;
                border: none;
                border-radius: 6px;
                padding: 10px 30px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #f0f0f0;
            }
        """)
        recharge_btn.setFixedWidth(150)
        balance_layout.addWidget(recharge_btn)

        main_layout.addWidget(balance_card)

        # Quick stats
        stats_layout = QHBoxLayout()
        stats_layout.setSpacing(20)

        stats = [
            ("本月消费", "¥ 456.78"),
            ("累计消费", "¥ 12,345.67"),
            ("可用优惠券", "3 张"),
        ]

        for label, value in stats:
            stat_card = self._create_stat_card(label, value)
            stats_layout.addWidget(stat_card)

        main_layout.addLayout(stats_layout)

        # Transaction history
        history_title = QLabel("消费明细")
        history_title.setStyleSheet("font-size: 18px; font-weight: bold; color: #e0e0e0;")
        main_layout.addWidget(history_title)

        # Table
        table = QTableWidget()
        table.setColumnCount(5)
        table.setHorizontalHeaderLabels(["时间", "类型", "金额", "余额", "备注"])
        table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        table.setStyleSheet("""
            QTableWidget {
                background-color: #2a2a2a;
                border: 1px solid #3a3a3a;
                border-radius: 8px;
                gridline-color: #3a3a3a;
            }
            QTableWidget::item {
                padding: 10px;
                color: #e0e0e0;
            }
            QTableWidget::item:selected {
                background-color: #00d4aa;
            }
            QHeaderView::section {
                background-color: #1a1a1a;
                color: #888;
                padding: 10px;
                border: none;
                border-bottom: 1px solid #3a3a3a;
            }
        """)

        # Sample data - 更多交易记录
        transactions = [
            ("2024-01-15 14:30", "渲染消费", "-¥ 123.45", "¥ 1,234.56", "作业 #12345"),
            ("2024-01-14 10:20", "充值", "+¥ 500.00", "¥ 1,358.01", "支付宝充值"),
            ("2024-01-13 16:45", "渲染消费", "-¥ 67.89", "¥ 858.01", "作业 #12344"),
            ("2024-01-13 09:15", "渲染消费", "-¥ 234.56", "¥ 925.90", "作业 #12343"),
            ("2024-01-12 18:30", "充值", "+¥ 1000.00", "¥ 1,160.46", "微信充值"),
            ("2024-01-12 14:20", "渲染消费", "-¥ 45.67", "¥ 160.46", "作业 #12342"),
            ("2024-01-11 11:10", "渲染消费", "-¥ 89.12", "¥ 206.13", "作业 #12341"),
            ("2024-01-10 16:40", "渲染消费", "-¥ 156.78", "¥ 295.25", "作业 #12340"),
            ("2024-01-09 13:25", "充值", "+¥ 500.00", "¥ 452.03", "支付宝充值"),
            ("2024-01-09 10:15", "渲染消费", "-¥ 78.90", "¥ -47.97", "作业 #12339"),
            ("2024-01-08 15:30", "渲染消费", "-¥ 123.45", "¥ 30.93", "作业 #12338"),
            ("2024-01-07 14:20", "渲染消费", "-¥ 56.78", "¥ 154.38", "作业 #12337"),
            ("2024-01-06 11:10", "充值", "+¥ 300.00", "¥ 211.16", "微信充值"),
            ("2024-01-05 16:45", "渲染消费", "-¥ 89.12", "¥ -88.84", "作业 #12336"),
            ("2024-01-04 09:30", "渲染消费", "-¥ 67.89", "¥ 0.28", "作业 #12335"),
        ]

        table.setRowCount(len(transactions))
        for i, row_data in enumerate(transactions):
            for j, cell_data in enumerate(row_data):
                item = QTableWidgetItem(cell_data)
                item.setTextAlignment(Qt.AlignmentFlag.AlignCenter | Qt.AlignmentFlag.AlignVCenter)
                if "+" in cell_data:
                    item.setForeground(Qt.GlobalColor.green)
                elif "-" in cell_data:
                    item.setForeground(Qt.GlobalColor.red)
                table.setItem(i, j, item)

        # 设置表格最小高度和伸展因子，让表格占据剩余空间
        table.setMinimumHeight(400)
        main_layout.addWidget(table, 1)  # stretch factor = 1

    def _create_stat_card(self, label: str, value: str) -> QFrame:
        """Create a statistics card."""
        card = QFrame()
        card.setStyleSheet("""
            QFrame {
                background-color: #2a2a2a;
                border: 1px solid #3a3a3a;
                border-radius: 8px;
                padding: 20px;
            }
        """)

        layout = QVBoxLayout(card)

        label_widget = QLabel(label)
        label_widget.setStyleSheet("font-size: 14px; color: #888;")
        layout.addWidget(label_widget)

        value_widget = QLabel(value)
        value_widget.setStyleSheet("font-size: 20px; font-weight: bold; color: #e0e0e0;")
        layout.addWidget(value_widget)

        return card
