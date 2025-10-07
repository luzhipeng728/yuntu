"""Job detail screen for viewing render job details."""

from typing import Optional

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QCheckBox,
    QDialog,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QScrollArea,
    QVBoxLayout,
    QWidget,
)

from src.views.components.data_table import DataTable
from src.views.components.search_bar import SearchBar


class JobDetailDialog(QDialog):
    """
    Job detail dialog.

    Shows detailed information about a render job including:
    - Preview image
    - Frame list with status
    - Cost information
    - Configuration details
    """

    def __init__(self, job_data: dict, parent: Optional[QWidget] = None) -> None:
        """
        Initialize job detail dialog.

        Args:
            job_data: Job data dictionary.
            parent: Parent widget.
        """
        super().__init__(parent)

        self.job_data = job_data
        self.setWindowTitle(job_data.get("scene_name", "作业详情"))
        self.setModal(True)
        self.resize(1200, 800)

        self.setStyleSheet(
            """
            QDialog {
                background-color: #1a1a1a;
            }
            QLabel {
                color: #e0e0e0;
            }
            QPushButton {
                background-color: #2a2a2a;
                color: #e0e0e0;
                border: 1px solid #3a3a3a;
                padding: 8px 16px;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #3a3a3a;
            }
            #closeButton {
                background: transparent;
                border: none;
                color: #888;
                font-size: 24px;
                padding: 5px 10px;
            }
            #closeButton:hover {
                color: #fff;
            }
            """
        )

        self._init_ui()

    def _init_ui(self) -> None:
        """Initialize UI."""
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Header
        self._create_header(main_layout)

        # Cost info bar
        self._create_cost_bar(main_layout)

        # Content area
        content_widget = QWidget()
        content_layout = QHBoxLayout(content_widget)
        content_layout.setContentsMargins(20, 20, 20, 20)

        # Left panel - Preview and info
        self._create_left_panel(content_layout)

        # Right panel - Frame list
        self._create_right_panel(content_layout)

        main_layout.addWidget(content_widget, 1)

    def _create_header(self, layout: QVBoxLayout) -> None:
        """Create header with title and close button."""
        header = QWidget()
        header.setStyleSheet("background-color: #1a1a1a; border-bottom: 1px solid #2a2a2a;")
        header_layout = QHBoxLayout(header)
        header_layout.setContentsMargins(20, 15, 20, 15)

        title = QLabel(self.job_data.get("scene_name", ""))
        title.setStyleSheet("font-size: 16px; font-weight: bold;")
        header_layout.addWidget(title)

        header_layout.addStretch()

        close_btn = QPushButton("✕")
        close_btn.setObjectName("closeButton")
        close_btn.clicked.connect(self.close)
        header_layout.addWidget(close_btn)

        layout.addWidget(header)

    def _create_cost_bar(self, layout: QVBoxLayout) -> None:
        """Create cost information bar."""
        cost_bar = QWidget()
        cost_bar.setStyleSheet(
            """
            background-color: rgba(42, 42, 42, 0.5);
            border-bottom: 1px solid #2a2a2a;
            padding: 15px 20px;
            """
        )

        cost_layout = QHBoxLayout(cost_bar)

        # Cost items
        items = [
            ("实际扣费:", "¢0.10"),
            ("总时长:", "2分55秒"),
            ("每帧平均消耗时间:", "2分55秒"),
            ("每帧平均消耗金额:", "¥: 0.447"),
        ]

        for label, value in items:
            item_label = QLabel(f"{label} <b>{value}</b>")
            item_label.setStyleSheet("color: #e0e0e0;")
            cost_layout.addWidget(item_label)

        cost_layout.addStretch()

        layout.addWidget(cost_bar)

    def _create_left_panel(self, layout: QHBoxLayout) -> None:
        """Create left panel with preview and info."""
        left_panel = QWidget()
        left_panel.setFixedWidth(350)
        left_layout = QVBoxLayout(left_panel)
        left_layout.setSpacing(15)

        # Preview image
        preview_widget = QWidget()
        preview_widget.setFixedHeight(200)
        preview_widget.setStyleSheet(
            """
            background-color: #2a2a2a;
            border: 1px solid #3a3a3a;
            border-radius: 4px;
            """
        )
        preview_layout = QVBoxLayout(preview_widget)

        # Preview toolbar
        toolbar = QWidget()
        toolbar_layout = QHBoxLayout(toolbar)
        toolbar_layout.setContentsMargins(10, 10, 10, 10)

        preview_btn = QPushButton("👁️")
        save_btn = QPushButton("💾")
        play_btn = QPushButton("▶️ 动画预览")

        toolbar_layout.addWidget(preview_btn)
        toolbar_layout.addWidget(save_btn)
        toolbar_layout.addWidget(play_btn)
        toolbar_layout.addStretch()

        preview_layout.addWidget(toolbar)
        preview_layout.addStretch()

        left_layout.addWidget(preview_widget)

        # Frame info
        frame_label = QLabel("1 帧")
        frame_label.setStyleSheet("font-size: 14px; color: #888;")
        left_layout.addWidget(frame_label)

        # Output file
        output_label = QLabel("masterLayer_0001.exr")
        output_label.setStyleSheet("font-size: 13px;")
        left_layout.addWidget(output_label)

        # Info items
        info_items = [
            ("帧序列名", "wuehcn_V01/masterL..."),
            ("作业ID", "1G217358510"),
            ("提交时间", "2025-09-16 19:22:10"),
            ("软件配置", "Maya 2025"),
            ("插件配置", "mtoa 5.5.4"),
            ("相机", "camera:cameraShape1"),
        ]

        for label, value in info_items:
            item_widget = QWidget()
            item_layout = QVBoxLayout(item_widget)
            item_layout.setContentsMargins(0, 5, 0, 5)
            item_layout.setSpacing(5)

            label_widget = QLabel(label)
            label_widget.setStyleSheet("color: #888; font-size: 12px;")
            item_layout.addWidget(label_widget)

            value_widget = QLabel(value)
            value_widget.setStyleSheet("color: #e0e0e0; font-size: 13px;")
            item_layout.addWidget(value_widget)

            left_layout.addWidget(item_widget)

        left_layout.addStretch()
        layout.addWidget(left_panel)

    def _create_right_panel(self, layout: QHBoxLayout) -> None:
        """Create right panel with frame list."""
        right_panel = QWidget()
        right_layout = QVBoxLayout(right_panel)
        right_layout.setSpacing(15)

        # Status summary
        status_bar = QWidget()
        status_layout = QHBoxLayout(status_bar)
        status_layout.setContentsMargins(0, 0, 0, 0)

        status_items = [
            ("已完成", "1", "#00d4aa"),
            ("渲染中", "0", "#3498db"),
            ("失败", "0", "#e74c3c"),
            ("停止", "9", "#f39c12"),
        ]

        for label, count, color in status_items:
            item_label = QLabel(f"{label} <b style='color: {color};'>{count}</b>")
            status_layout.addWidget(item_label)

        status_layout.addStretch()

        # Search and filter
        filter_checkbox = QCheckBox("筛选失败帧")
        filter_checkbox.setStyleSheet("color: #e0e0e0;")
        status_layout.addWidget(filter_checkbox)

        search_bar = SearchBar(placeholder="单帧或帧范围，支持组合搜索")
        search_bar.setFixedWidth(300)
        status_layout.addWidget(search_bar)

        right_layout.addWidget(status_bar)

        # Frame table
        columns = [
            {"key": "frame", "label": "帧任务", "width": 100},
            {"key": "status", "label": "渲染状态", "width": 120},
            {"key": "duration", "label": "时长", "width": 100},
            {"key": "cost", "label": "渲染费用", "width": 150},
            {"key": "extra_cost", "label": "附加费用", "width": 100},
        ]

        frame_table = DataTable(columns=columns)

        # Sample frame data
        frame_data = [
            {
                "frame": "1(优先)",
                "status": "已完成",
                "duration": "00:02:55",
                "cost": "¢0.1000(欠费¢0.3470)",
                "extra_cost": "",
            },
            {
                "frame": "6(优先)",
                "status": "停止",
                "duration": "00:03:33",
                "cost": "",
                "extra_cost": "",
            },
            {
                "frame": "10(优先)",
                "status": "停止",
                "duration": "00:03:33",
                "cost": "",
                "extra_cost": "",
            },
        ]

        for i in range(2, 10):
            frame_data.append(
                {
                    "frame": str(i),
                    "status": "停止",
                    "duration": "",
                    "cost": "",
                    "extra_cost": "",
                }
            )

        frame_table.set_data(frame_data)

        right_layout.addWidget(frame_table, 1)
        layout.addWidget(right_panel, 1)
