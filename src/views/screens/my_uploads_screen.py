"""My uploads screen for viewing upload tasks."""

from typing import Optional

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QVBoxLayout,
    QWidget,
)

from src.utils.icon_helper import IconHelper
from src.views.base_view import BaseView
from src.views.components.data_table import DataTable
from src.views.components.empty_state import EmptyState
from src.views.components.search_bar import SearchBar


class MyUploadsScreen(BaseView):
    """
    My uploads screen.

    Features:
    - Upload task list
    - Upload progress tracking
    - Search and filter
    - Empty state display
    """

    def __init__(self, parent: Optional[QWidget] = None, router=None) -> None:
        """
        Initialize my uploads screen.

        Args:
            parent: Parent widget.
            router: Router instance for navigation.
        """
        self.router = router
        super().__init__(parent)

    def on_init(self) -> None:
        """Initialize screen UI."""
        self.setObjectName("myUploadsScreen")

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Tab navigation with search in same row
        self._create_tab_navigation(main_layout)

        # Data table or empty state
        self._create_content_area(main_layout)

        # Bottom status bar
        self._create_bottom_status(main_layout)

        # Connect search
        self.search_bar.textChanged.connect(self._on_search)

    def _create_tab_navigation(self, layout: QVBoxLayout) -> None:
        """Create tab navigation."""
        from PyQt6.QtWidgets import QPushButton

        tab_widget = QWidget()
        tab_widget.setObjectName("tabNavigation")
        tab_widget.setStyleSheet(
            """
            #tabNavigation {
                background-color: #1a1a1a;
                border-bottom: 1px solid #2a2a2a;
            }
            QPushButton {
                background: transparent;
                color: #888;
                border: none;
                padding: 15px 25px;
                font-size: 14px;
                border-bottom: 3px solid transparent;
            }
            QPushButton:hover {
                color: #ccc;
            }
            QPushButton[active="true"] {
                color: #00d4aa;
                border-bottom: 3px solid #00d4aa;
            }
            """
        )

        tab_layout = QHBoxLayout(tab_widget)
        tab_layout.setContentsMargins(20, 0, 20, 0)
        tab_layout.setSpacing(5)

        tabs = [
            (" 分析列表", "analysis", "analysis"),
            (" 我的上传", "uploads", "upload"),
            (" 渲染作业", "jobs", "render"),
            (" 我的下载", "downloads", "download"),
        ]

        for text, tab_id, icon_name in tabs:
            btn = QPushButton(text)
            btn.setIcon(IconHelper.get_icon(icon_name, 18, "#00d4aa" if tab_id == "uploads" else "#888"))
            if tab_id == "uploads":
                btn.setProperty("active", "true")

            # Connect click event to navigate
            if self.router:
                if tab_id == "analysis":
                    btn.clicked.connect(lambda checked, r="/analysis": self.router.navigate(r))
                elif tab_id == "uploads":
                    btn.clicked.connect(lambda checked, r="/uploads": self.router.navigate(r))
                elif tab_id == "jobs":
                    btn.clicked.connect(lambda checked, r="/jobs": self.router.navigate(r))
                elif tab_id == "downloads":
                    btn.clicked.connect(lambda checked, r="/downloads": self.router.navigate(r))

            tab_layout.addWidget(btn)

        tab_layout.addStretch()

        # Search bar in same row
        self.search_bar = SearchBar(placeholder="搜索 作业号/场景名/层名")
        self.search_bar.setFixedWidth(250)
        tab_layout.addWidget(self.search_bar)

        layout.addWidget(tab_widget)

    def _create_content_area(self, layout: QVBoxLayout) -> None:
        """Create content area with table or empty state."""
        # Define columns
        columns = [
            {"key": "scene_name", "label": "场景名", "width": 250},
            {"key": "job_id", "label": "作业号", "width": 150},
            {"key": "status", "label": "状态", "width": 120},
            {"key": "speed", "label": "速度", "width": 120},
            {"key": "progress", "label": "进度", "width": 150},
            {"key": "verify_progress", "label": "校验进度", "width": 120},
            {"key": "assets", "label": "资产", "width": 100},
        ]

        self.data_table = DataTable(columns=columns, selectable=True)

        # Empty state
        self.empty_state = self._create_empty_state()

        # Initially show empty state
        self.data_table.setVisible(False)
        self.empty_state.setVisible(True)

        layout.addWidget(self.data_table, 1)
        layout.addWidget(self.empty_state, 1)

    def _create_empty_state(self) -> QWidget:
        """Create empty state widget."""
        return EmptyState(icon="📤", message="暂无上传作业\n输出图片请及时下载，默认保留20天，过期系统自动删除。若有特殊需求，请联系在线客服。")

    def _create_bottom_status(self, layout: QVBoxLayout) -> None:
        """Create bottom status bar."""
        status_widget = QWidget()
        status_widget.setObjectName("bottomStatus")
        status_widget.setStyleSheet("""
            #bottomStatus {
                background-color: #0a0a0a;
                border-top: 1px solid #2a2a2a;
                padding: 8px 20px;
            }
        """)

        status_layout = QHBoxLayout(status_widget)
        status_layout.setContentsMargins(0, 0, 0, 0)

        status_label = QLabel("🔊 输出图片请及时下载，默认保留20天，过期系统自动删除。若有特殊需求，请联系在线客服。")
        status_label.setStyleSheet("color: #808080; font-size: 12px;")
        status_layout.addWidget(status_label)

        status_layout.addStretch()

        proxy_label = QLabel("RaySyncProxy(电信)")
        proxy_label.setStyleSheet("color: #808080; font-size: 12px;")
        status_layout.addWidget(proxy_label)

        layout.addWidget(status_widget)

    def _on_search(self, text: str) -> None:
        """Handle search text change."""
        print(f"Searching uploads for: {text}")
        # In real app: filter table data based on search text

    def set_uploads(self, uploads: list) -> None:
        """
        Set upload data.

        Args:
            uploads: List of upload data.
        """
        if uploads:
            self.data_table.set_data(uploads)
            self.data_table.setVisible(True)
            self.empty_state.setVisible(False)
        else:
            self.data_table.setVisible(False)
            self.empty_state.setVisible(True)
