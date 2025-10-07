"""Job detail dialog for viewing render job details."""

from typing import Optional

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QDialog,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QScrollArea,
    QTabWidget,
    QVBoxLayout,
    QWidget,
    QTableWidget,
    QTableWidgetItem,
    QCheckBox,
    QComboBox,
    QHeaderView,
)

from src.views.components.status_indicator import StatusIndicator


class JobDetailDialog(QDialog):
    """
    Job detail dialog showing comprehensive rendering job information.

    Features:
    - Job statistics and info
    - Frame list with status
    - Thumbnail preview
    - Search and filter frames
    """

    def __init__(self, job_data: dict, parent: Optional[QWidget] = None) -> None:
        """
        Initialize job detail dialog.

        Args:
            job_data: Dictionary containing job information
            parent: Parent widget
        """
        super().__init__(parent)
        self.job_data = job_data

        self.setWindowTitle(job_data.get("scene_name", "Job Details"))
        self.setMinimumSize(1200, 800)
        self.setStyleSheet("""
            QDialog {
                background-color: #0a0a0a;
            }
        """)

        self._setup_ui()

    def _setup_ui(self) -> None:
        """Setup dialog UI."""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # Header
        self._create_header(layout)

        # Stats bar
        self._create_stats_bar(layout)

        # Left panel (thumbnail + job info) and right panel (frame list)
        content_layout = QHBoxLayout()
        self._create_left_panel(content_layout)
        self._create_right_panel(content_layout)
        layout.addLayout(content_layout, 1)

    def _create_header(self, layout: QVBoxLayout) -> None:
        """Create dialog header."""
        header = QWidget()
        header.setStyleSheet("""
            background-color: #0a0a0a;
            border-bottom: 1px solid #2a2a2a;
        """)
        header_layout = QHBoxLayout(header)
        header_layout.setContentsMargins(20, 15, 20, 15)

        # Title
        title_label = QLabel(self.job_data.get("scene_name", "Job Details"))
        title_label.setStyleSheet("font-size: 18px; font-weight: bold; color: #f0f0f0;")
        header_layout.addWidget(title_label)

        header_layout.addStretch()

        # Close button
        close_btn = QPushButton("✕")
        close_btn.setFixedSize(30, 30)
        close_btn.setStyleSheet("""
            QPushButton {
                background: transparent;
                border: none;
                color: #808080;
                font-size: 20px;
            }
            QPushButton:hover {
                color: #f0f0f0;
                background-color: #2a2a2a;
                border-radius: 4px;
            }
        """)
        close_btn.clicked.connect(self.close)
        header_layout.addWidget(close_btn)

        layout.addWidget(header)

    def _create_stats_bar(self, layout: QVBoxLayout) -> None:
        """Create statistics bar."""
        stats_widget = QWidget()
        stats_widget.setStyleSheet("""
            background-color: #1a1a1a;
            padding: 15px 20px;
            border-bottom: 1px solid #2a2a2a;
        """)

        stats_layout = QHBoxLayout(stats_widget)
        stats_layout.setSpacing(40)

        # Sample stats from screenshot
        stats = [
            ("实际扣费：", "C0.10", "#00d4aa"),
            ("总时长：", "2分55秒", "#f0f0f0"),
            ("每帧平均消耗时间：", "2分55秒", "#f0f0f0"),
            ("每帧平均消耗金额  ¥：", "0.447", "#f0f0f0"),
        ]

        for label, value, color in stats:
            label_widget = QLabel(label)
            label_widget.setStyleSheet("color: #888; font-size: 13px;")
            stats_layout.addWidget(label_widget)

            value_widget = QLabel(value)
            value_widget.setStyleSheet(f"color: {color}; font-size: 14px; font-weight: bold;")
            stats_layout.addWidget(value_widget)

        stats_layout.addStretch()

        layout.addWidget(stats_widget)

    def _create_left_panel(self, layout: QHBoxLayout) -> None:
        """Create left panel with thumbnail and job info."""
        left_panel = QWidget()
        left_panel.setFixedWidth(350)
        left_panel.setStyleSheet("background-color: #0a0a0a; border-right: 1px solid #2a2a2a;")

        left_layout = QVBoxLayout(left_panel)
        left_layout.setContentsMargins(20, 20, 20, 20)
        left_layout.setSpacing(15)

        # Thumbnail placeholder
        thumbnail = QLabel()
        thumbnail.setFixedHeight(200)
        thumbnail.setStyleSheet("""
            background-color: #1a1a1a;
            border: 1px solid #2a2a2a;
            border-radius: 4px;
        """)
        thumbnail.setAlignment(Qt.AlignmentFlag.AlignCenter)
        # Load first frame if available
        left_layout.addWidget(thumbnail)

        # Frame info
        frame_info = QLabel("1 帧")
        frame_info.setStyleSheet("color: #f0f0f0; font-size: 14px;")
        left_layout.addWidget(frame_info)

        # Layer info
        layer_label = QLabel("masterLayer_0001.exr")
        layer_label.setStyleSheet("color: #888; font-size: 12px;")
        left_layout.addWidget(layer_label)

        # Layer dropdown
        layer_dropdown = QComboBox()
        layer_dropdown.addItem("wuehcn_V01/masterL...")
        layer_dropdown.setStyleSheet("""
            QComboBox {
                background-color: #1a1a1a;
                border: 1px solid #2a2a2a;
                color: #f0f0f0;
                padding: 5px;
                border-radius: 4px;
            }
        """)
        left_layout.addWidget(layer_dropdown)

        # Job info section
        info_labels = [
            ("作业ID", self.job_data.get("job_id", "1G217358510")),
            ("提交时间", "2025-09-16 19:22:10"),
            ("软件配置", "Maya 2025"),
            ("插件配置", "mtoa 5.5.4"),
            ("相机", "camera:cameraShape1"),
        ]

        for label, value in info_labels:
            label_widget = QLabel(label)
            label_widget.setStyleSheet("color: #888; font-size: 12px; margin-top: 10px;")
            left_layout.addWidget(label_widget)

            value_widget = QLabel(value)
            value_widget.setStyleSheet("color: #f0f0f0; font-size: 13px;")
            value_widget.setWordWrap(True)
            left_layout.addWidget(value_widget)

        left_layout.addStretch()

        layout.addWidget(left_panel)

    def _create_right_panel(self, layout: QHBoxLayout) -> None:
        """Create right panel with frame list."""
        right_panel = QWidget()
        right_panel.setStyleSheet("background-color: #0a0a0a;")

        right_layout = QVBoxLayout(right_panel)
        right_layout.setContentsMargins(20, 20, 20, 20)
        right_layout.setSpacing(15)

        # Status tabs and search
        top_bar = QHBoxLayout()

        # Status tabs
        status_tabs = [
            ("已完成", 1),
            ("渲染中", 0),
            ("失败", 0),
            ("停止", 9),
        ]

        for status, count in status_tabs:
            btn = QPushButton(f"{status} {count}")
            btn.setCheckable(True)
            if status == "已完成":
                btn.setChecked(True)
            btn.setStyleSheet("""
                QPushButton {
                    background: transparent;
                    border: none;
                    color: #888;
                    padding: 8px 15px;
                    font-size: 14px;
                }
                QPushButton:checked {
                    color: #00d4aa;
                    border-bottom: 2px solid #00d4aa;
                }
                QPushButton:hover {
                    color: #ccc;
                }
            """)
            top_bar.addWidget(btn)

        top_bar.addStretch()

        # Filter checkbox
        filter_checkbox = QCheckBox("筛选失败帧")
        filter_checkbox.setStyleSheet("color: #888; font-size: 13px;")
        top_bar.addWidget(filter_checkbox)

        # Search
        search_box = QLineEdit()
        search_box.setPlaceholderText("单帧或顺序范围，支持组合搜索")
        search_box.setFixedWidth(300)
        search_box.setStyleSheet("""
            QLineEdit {
                background-color: #1a1a1a;
                border: 1px solid #2a2a2a;
                color: #f0f0f0;
                padding: 6px 12px;
                border-radius: 4px;
            }
        """)
        top_bar.addWidget(search_box)

        right_layout.addLayout(top_bar)

        # Frame table
        self.frame_table = QTableWidget()
        self.frame_table.setColumnCount(5)
        self.frame_table.setHorizontalHeaderLabels(["帧任务", "渲染状态", "时长", "渲染费用", "附加费用"])

        self.frame_table.horizontalHeader().setStretchLastSection(False)
        self.frame_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeMode.Interactive)
        self.frame_table.setColumnWidth(0, 150)
        self.frame_table.setColumnWidth(1, 200)
        self.frame_table.setColumnWidth(2, 150)
        self.frame_table.setColumnWidth(3, 200)
        self.frame_table.setColumnWidth(4, 150)

        self.frame_table.verticalHeader().setVisible(False)
        self.frame_table.setAlternatingRowColors(False)
        self.frame_table.setStyleSheet("""
            QTableWidget {
                background-color: #0a0a0a;
                border: 1px solid #2a2a2a;
                gridline-color: #2a2a2a;
            }
            QTableWidget::item {
                padding: 8px;
                color: #f0f0f0;
                border-bottom: 1px solid #1a1a1a;
            }
            QTableWidget::item:selected {
                background-color: #00d4aa20;
            }
            QHeaderView::section {
                background-color: #1a1a1a;
                color: #888;
                padding: 10px;
                border: none;
                border-bottom: 1px solid #2a2a2a;
                font-size: 12px;
            }
        """)

        # Sample data
        frames_data = [
            ("1(优先)", "已完成", "00:02:55", "C0.1000(欠费0.3470)", "-"),
        ]

        self.frame_table.setRowCount(len(frames_data))
        for row, (frame, status, duration, cost, extra) in enumerate(frames_data):
            # Frame
            self.frame_table.setItem(row, 0, QTableWidgetItem(frame))

            # Status - use widget
            status_widget = StatusIndicator("已完成")
            self.frame_table.setCellWidget(row, 1, status_widget)

            # Duration
            self.frame_table.setItem(row, 2, QTableWidgetItem(duration))

            # Cost (highlighted in green)
            cost_item = QTableWidgetItem(cost)
            cost_item.setForeground(Qt.GlobalColor.green) if "C0" in cost else None
            self.frame_table.setItem(row, 3, cost_item)

            # Extra
            self.frame_table.setItem(row, 4, QTableWidgetItem(extra))

        right_layout.addWidget(self.frame_table)

        layout.addWidget(right_panel, 1)
