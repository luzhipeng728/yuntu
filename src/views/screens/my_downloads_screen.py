"""My downloads screen for viewing download tasks."""

from typing import Optional

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QAction
from PyQt6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QMenu,
    QVBoxLayout,
    QWidget,
)

from src.utils.icon_helper import IconHelper
from src.views.base_view import BaseView
from src.views.components.data_table import DataTable
from src.views.components.dropdown import Dropdown
from src.views.components.empty_state import EmptyState
from src.views.components.search_bar import SearchBar


class MyDownloadsScreen(BaseView):
    """
    My downloads screen.

    Features:
    - Download task list
    - Download progress tracking
    - Time range filter
    - Search functionality
    - Empty state display
    """

    def __init__(self, parent: Optional[QWidget] = None, router=None) -> None:
        """
        Initialize my downloads screen.

        Args:
            parent: Parent widget.
            router: Router instance for navigation.
        """
        self.router = router
        super().__init__(parent)

    def on_init(self) -> None:
        """Initialize screen UI."""
        self.setObjectName("myDownloadsScreen")

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Tab navigation with filters and search
        self._create_tab_navigation(main_layout)

        # Data table or empty state
        self._create_content_area(main_layout)

        # Footer note
        self._create_footer(main_layout)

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
            btn.setIcon(IconHelper.get_icon(icon_name, 18, "#00d4aa" if tab_id == "downloads" else "#888"))
            if tab_id == "downloads":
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

        # Time range dropdown in same row
        time_options = [
            {"label": "最近一周", "value": "week"},
            {"label": "最近一个月", "value": "month"},
            {"label": "最近三个月", "value": "3months"},
            {"label": "全部", "value": "all"},
        ]

        self.time_filter = Dropdown(
            label="",
            options=time_options,
            default_index=0,
        )
        self.time_filter.setFixedWidth(150)
        tab_layout.addWidget(self.time_filter)

        tab_layout.addStretch()

        # Search bar in same row
        self.search_bar = SearchBar(placeholder="搜索 作业号/场景名")
        self.search_bar.setFixedWidth(250)
        tab_layout.addWidget(self.search_bar)

        layout.addWidget(tab_widget)

    def _create_content_area(self, layout: QVBoxLayout) -> None:
        """Create content area with table or empty state."""
        # Define columns
        columns = [
            {"key": "project", "label": "项目", "width": 250},
            {"key": "asset_size", "label": "资产大小", "width": 120},
            {"key": "asset_count", "label": "资产数量", "width": 100},
            {"key": "level", "label": "等级", "width": 100},
            {"key": "type", "label": "类型", "width": 100},
            {"key": "start_time", "label": "开始时间", "width": 180},
            {"key": "end_time", "label": "结束时间", "width": 180},
        ]

        self.data_table = DataTable(columns=columns, selectable=True)

        # Add context menu
        self.data_table.table.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.data_table.table.customContextMenuRequested.connect(self._show_context_menu)

        # Empty state
        self.empty_state = EmptyState(icon="📥", message="暂无下载作业")

        # Initially show empty state
        self.data_table.setVisible(False)
        self.empty_state.setVisible(True)

        layout.addWidget(self.data_table, 1)
        layout.addWidget(self.empty_state, 1)

    def _show_context_menu(self, position) -> None:
        """Show context menu for download actions."""
        menu = QMenu(self)
        menu.setStyleSheet(
            """
            QMenu {
                background-color: #2a2a2a;
                border: 1px solid #3a3a3a;
                padding: 5px 0;
            }
            QMenu::item {
                padding: 8px 30px;
                color: #e0e0e0;
            }
            QMenu::item:selected {
                background-color: #3a3a3a;
                color: #00d4aa;
            }
            QMenu::separator {
                height: 1px;
                background: #3a3a3a;
                margin: 5px 0;
            }
            """
        )

        # Menu actions matching screenshot
        refresh_action = QAction("🔄 刷新", self)
        start_download_action = QAction("开始下载", self)
        pause_download_action = QAction("暂停下载", self)
        transfer_details_action = QAction("传输详情", self)
        delete_job_action = QAction("删除作业", self)
        delete_download_action = QAction("删除下载完成作业", self)

        # Copy submenu
        copy_menu = QMenu("复制", self)
        copy_menu.setStyleSheet(menu.styleSheet())

        # Priority submenu
        priority_menu = QMenu("优先级调整", self)
        priority_menu.setStyleSheet(menu.styleSheet())

        open_catalog_action = QAction("打开目录", self)

        # Add actions to menu
        menu.addAction(refresh_action)
        menu.addSeparator()
        menu.addAction(start_download_action)
        menu.addAction(pause_download_action)
        menu.addAction(transfer_details_action)
        menu.addSeparator()
        menu.addAction(delete_job_action)
        menu.addAction(delete_download_action)
        menu.addSeparator()
        menu.addMenu(copy_menu)
        menu.addMenu(priority_menu)
        menu.addSeparator()
        menu.addAction(open_catalog_action)

        # Add copy actions
        copy_menu.addAction(QAction("复制项目名", self))
        copy_menu.addAction(QAction("复制文件路径", self))

        # Add priority actions
        priority_menu.addAction(QAction("高", self))
        priority_menu.addAction(QAction("中", self))
        priority_menu.addAction(QAction("低", self))

        # Connect signals
        refresh_action.triggered.connect(self._refresh_downloads)
        start_download_action.triggered.connect(self._start_download)
        pause_download_action.triggered.connect(self._pause_download)
        transfer_details_action.triggered.connect(self._show_transfer_details)
        delete_job_action.triggered.connect(self._delete_job)
        delete_download_action.triggered.connect(self._delete_completed)
        open_catalog_action.triggered.connect(self._open_directory)

        # Show menu
        menu.exec(self.data_table.table.viewport().mapToGlobal(position))

    def _create_footer(self, layout: QVBoxLayout) -> None:
        """Create footer with note."""
        footer = QWidget()
        footer.setStyleSheet(
            """
            background-color: #1a1a1a;
            border-top: 1px solid #2a2a2a;
            padding: 10px 20px;
            """
        )

        footer_layout = QHBoxLayout(footer)
        footer_layout.setContentsMargins(0, 0, 0, 0)

        note_label = QLabel("🔔 6自动清除，若有特殊需求，请联系在线客服。")
        note_label.setStyleSheet("color: #888; font-size: 12px;")
        footer_layout.addWidget(note_label)

        footer_layout.addStretch()

        layout.addWidget(footer)

    def _refresh_downloads(self) -> None:
        """Refresh download list."""
        print("Refreshing downloads...")

    def _start_download(self) -> None:
        """Start download."""
        selected = self.data_table.get_selected_rows()
        if selected:
            print(f"Starting download: {selected[0]}")

    def _pause_download(self) -> None:
        """Pause download."""
        selected = self.data_table.get_selected_rows()
        if selected:
            print(f"Pausing download: {selected[0]}")

    def _show_transfer_details(self) -> None:
        """Show transfer details."""
        print("Showing transfer details...")

    def _delete_job(self) -> None:
        """Delete job."""
        selected = self.data_table.get_selected_rows()
        if selected:
            print(f"Deleting job: {selected[0]}")

    def _delete_completed(self) -> None:
        """Delete completed downloads."""
        print("Deleting completed downloads...")

    def _open_directory(self) -> None:
        """Open download directory."""
        import subprocess
        import sys

        download_path = "C:/RenderFarm/Download" if sys.platform == "win32" else "~/Downloads"
        if sys.platform == "win32":
            subprocess.Popen(f'explorer "{download_path}"')
        elif sys.platform == "darwin":
            subprocess.Popen(["open", download_path])
        else:
            subprocess.Popen(["xdg-open", download_path])

    def set_downloads(self, downloads: list) -> None:
        """
        Set download data.

        Args:
            downloads: List of download data.
        """
        if downloads:
            self.data_table.set_data(downloads)
            self.data_table.setVisible(True)
            self.empty_state.setVisible(False)
        else:
            self.data_table.setVisible(False)
            self.empty_state.setVisible(True)
