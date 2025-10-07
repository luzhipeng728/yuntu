"""Render jobs screen for job list and management."""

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
from src.views.components.pagination import Pagination
from src.views.components.search_bar import SearchBar
from src.views.components.status_badge import StatusBadge


class RenderJobsScreen(BaseView):
    """
    Render jobs list screen.

    Features:
    - Job list with filtering
    - Status indicators
    - Progress display
    - Time range filter
    - Search functionality
    - Pagination
    """

    def __init__(self, parent: Optional[QWidget] = None, router=None) -> None:
        """
        Initialize render jobs screen.

        Args:
            parent: Parent widget.
            router: Router instance for navigation.
        """
        self.router = router
        super().__init__(parent)

    def on_init(self) -> None:
        """Initialize screen UI."""
        self.setObjectName("renderJobsScreen")

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Tab navigation with filters in same row
        self._create_tab_navigation(main_layout)

        # Data table
        self._create_data_table(main_layout)

        # Pagination
        self._create_pagination(main_layout)

        # Bottom status bar
        self._create_bottom_status(main_layout)

        # Load initial data
        self._load_data()

    def _create_tab_navigation(self, layout: QVBoxLayout) -> None:
        """Create tab navigation."""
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

        from PyQt6.QtWidgets import QPushButton

        tabs = [
            (" 分析列表", "analysis", "analysis"),
            (" 我的上传", "uploads", "upload"),
            (" 渲染作业", "jobs", "render"),
            (" 我的下载", "downloads", "download"),
        ]

        for text, tab_id, icon_name in tabs:
            btn = QPushButton(text)
            btn.setIcon(IconHelper.get_icon(icon_name, 18, "#00d4aa" if tab_id == "jobs" else "#888"))
            if tab_id == "jobs":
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

        # Add time filter and search in the same row
        # Time range dropdown
        time_options = [
            {"label": "最近一个月", "value": "month"},
            {"label": "最近三个月", "value": "3months"},
            {"label": "最近半年", "value": "6months"},
            {"label": "最近一年", "value": "year"},
            {"label": "全部", "value": "all"},
        ]

        self.time_filter = Dropdown(
            label="",
            options=time_options,
            default_index=0,
        )
        self.time_filter.setFixedWidth(200)
        tab_layout.addWidget(self.time_filter)

        tab_layout.addStretch()

        # Search bar in same row
        self.search_bar = SearchBar(placeholder="搜索")
        self.search_bar.setFixedWidth(250)
        tab_layout.addWidget(self.search_bar)

        clear_btn = QPushButton("清除")
        clear_btn.setObjectName("clearButton")
        tab_layout.addWidget(clear_btn)

        layout.addWidget(tab_widget)

    def _create_data_table(self, layout: QVBoxLayout) -> None:
        """Create data table."""
        # Define columns matching the screenshot
        columns = [
            {
                "key": "scene_name",
                "label": "场景名",
                "width": 250,
                "formatter": self._format_scene_name,
            },
            {"key": "job_id", "label": "作业ID", "width": 150},
            {
                "key": "status",
                "label": "状态",
                "width": 140,
                "formatter": self._format_status,
            },
            {
                "key": "progress",
                "label": "完成进度",
                "width": 120,
                "formatter": self._format_progress,
            },
            {"key": "rendering", "label": "渲染中", "width": 100},
            {"key": "failed", "label": "失败帧", "width": 80},
            {"key": "frame_range", "label": "帧范围", "width": 150},
        ]

        self.data_table = DataTable(columns=columns, selectable=True, multi_select=True)
        self.data_table.rowDoubleClicked.connect(self._on_job_double_clicked)

        # Add context menu
        self.data_table.table.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.data_table.table.customContextMenuRequested.connect(self._show_context_menu)

        layout.addWidget(self.data_table, 1)

    def _create_pagination(self, layout: QVBoxLayout) -> None:
        """Create pagination."""
        self.pagination = Pagination(total=17, page=1, page_size=20)
        self.pagination.pageChanged.connect(self._on_page_changed)

        layout.addWidget(self.pagination)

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

        # Status text (e.g., "系统在线稳定。")
        status_label = QLabel("🔊 系统在线稳定。")
        status_label.setStyleSheet("color: #808080; font-size: 12px;")
        status_layout.addWidget(status_label)

        status_layout.addStretch()

        # Right side text (e.g., "RaySyncProxy(电信)")
        proxy_label = QLabel("RaySyncProxy(电信)")
        proxy_label.setStyleSheet("color: #808080; font-size: 12px;")
        status_layout.addWidget(proxy_label)

        layout.addWidget(status_widget)

    def _format_scene_name(self, value: str):
        """Format scene name with software icon."""
        from PyQt6.QtWidgets import QWidget, QHBoxLayout, QLabel

        # Create widget container
        container = QWidget()
        layout = QHBoxLayout(container)
        layout.setContentsMargins(8, 0, 0, 0)
        layout.setSpacing(8)

        # Determine software icon based on file extension or scene name
        if "unreal" in value.lower() or ".upr" in value.lower():
            icon_label = IconHelper.get_label("unreal", 20)
        elif ".max" in value.lower():
            icon_label = QLabel("M")  # 3ds Max - placeholder
            icon_label.setStyleSheet("color: #888; font-weight: bold;")
        else:
            icon_label = IconHelper.get_label("maya", 20)

        layout.addWidget(icon_label)

        # Scene name text
        text_label = QLabel(value)
        text_label.setStyleSheet("color: #f0f0f0;")
        layout.addWidget(text_label)
        layout.addStretch()

        return container

    def _format_status(self, value: str):
        """Format status with colored indicator."""
        from src.views.components.status_indicator import StatusIndicator

        return StatusIndicator(value)

    def _format_progress(self, value: int):
        """Format progress with progress bar."""
        from src.views.components.progress_bar import ProgressBar

        return ProgressBar(value)

    def _load_data(self) -> None:
        """Load job data."""
        # Sample data matching screenshot
        sample_data = [
            {
                "scene_name": "wuehcn_V01.mb-d...",
                "job_id": "1G217358510",
                "status": "停止(欠卷)",
                "progress": 10,
                "rendering": "1 / 10",
                "failed": "0",
                "frame_range": "1-10",
            },
            {
                "scene_name": "闪期|DarkRuins.upr...",
                "job_id": "1G216116782",
                "status": "停止",
                "progress": 0,
                "rendering": "0 / 61",
                "failed": "0",
                "frame_range": "850-910[1]",
            },
            {
                "scene_name": "闪期|DarkRuins.upr...",
                "job_id": "1G216108654",
                "status": "测试完成",
                "progress": 4,
                "rendering": "3 / 61",
                "failed": "0",
                "frame_range": "850-910[1]",
            },
            {
                "scene_name": "闪期|cxy_sq0110_s...",
                "job_id": "1G216045538",
                "status": "测试完成",
                "progress": 12,
                "rendering": "3 / 25",
                "failed": "0",
                "frame_range": "1000-1024[1]",
            },
            {
                "scene_name": "闪期|DarkRuins.upr...",
                "job_id": "1G216015396",
                "status": "测试完成",
                "progress": 4,
                "rendering": "3 / 61",
                "failed": "0",
                "frame_range": "850-910[1]",
            },
            {
                "scene_name": "闪期|DarkRuins.upr...",
                "job_id": "1G215999342",
                "status": "测试完成",
                "progress": 4,
                "rendering": "3 / 61",
                "failed": "0",
                "frame_range": "850-910[1]",
            },
            {
                "scene_name": "闪期|DarkRuins.upr...",
                "job_id": "1G215990164",
                "status": "测试完成",
                "progress": 4,
                "rendering": "3 / 61",
                "failed": "0",
                "frame_range": "850-910[1]",
            },
            {
                "scene_name": "闪期|wolf_fur_refV...",
                "job_id": "1G215887136",
                "status": "测试完成",
                "progress": 12,
                "rendering": "3 / 24",
                "failed": "0",
                "frame_range": "1-24[1]",
            },
            {
                "scene_name": "闪期|cxy_sq0110_s...",
                "job_id": "1G215883902",
                "status": "测试完成",
                "progress": 12,
                "rendering": "3 / 24",
                "failed": "0",
                "frame_range": "1001-1024[1]",
            },
            {
                "scene_name": "闪期|DarkRuins.upr...",
                "job_id": "1G215870380",
                "status": "测试完成",
                "progress": 1,
                "rendering": "1 / 61",
                "failed": "0",
                "frame_range": "850-910[1]",
            },
            {
                "scene_name": "闪期|DarkRuins.upr...",
                "job_id": "1G215868770",
                "status": "测试完成",
                "progress": 4,
                "rendering": "3 / 61",
                "failed": "0",
                "frame_range": "850-910[1]",
            },
            {
                "scene_name": "闪期|DarkRuins.upr...",
                "job_id": "1G215865186",
                "status": "测试完成",
                "progress": 1,
                "rendering": "1 / 66",
                "failed": "0",
                "frame_range": "840-905[1]",
            },
            {
                "scene_name": "闪期|DarkRuins.upr...",
                "job_id": "1G215864466",
                "status": "停止",
                "progress": 0,
                "rendering": "0 / 66",
                "failed": "0",
                "frame_range": "840-905[1]",
            },
            {
                "scene_name": "闪期|liiedao_light_t...",
                "job_id": "1G215788574",
                "status": "已完成",
                "progress": 100,
                "rendering": "120 / 120",
                "failed": "0",
                "frame_range": "1-120[1]",
            },
        ]

        self.data_table.set_data(sample_data)
        self.pagination.set_total(len(sample_data))

    def _on_job_double_clicked(self, row: int, data: dict) -> None:
        """Handle job double click - show job detail dialog."""
        from src.views.dialogs.job_detail_dialog import JobDetailDialog

        dialog = JobDetailDialog(data, self)
        dialog.exec()

    def _on_page_changed(self, page: int) -> None:
        """Handle page change - load new data."""
        print(f"Loading page {page}...")
        # In a real app, this would call an API to fetch data for the new page
        # For now, we just update the pagination display
        self.pagination.set_page(page)

    def _show_context_menu(self, position) -> None:
        """Show context menu for job actions."""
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

        # Main menu actions
        refresh_action = QAction("🔄 刷新作业", self)
        menu.addAction(refresh_action)

        start_action = QAction("开始作业", self)
        menu.addAction(start_action)

        full_speed_action = QAction("全速渲染", self)
        menu.addAction(full_speed_action)

        stop_action = QAction("停止作业", self)
        menu.addAction(stop_action)

        resubmit_action = QAction("重提", self)
        menu.addAction(resubmit_action)

        # Submenu for machine type
        machine_menu = QMenu("修改渲染机型", self)
        machine_menu.setStyleSheet(menu.styleSheet())
        machine_menu.addAction(QAction("经济型", self))
        machine_menu.addAction(QAction("标准型", self))
        machine_menu.addAction(QAction("高级型", self))
        menu.addMenu(machine_menu)

        modify_level_action = QAction("修改作业等级", self)
        menu.addAction(modify_level_action)

        menu.addSeparator()

        download_action = QAction("开始下载", self)
        menu.addAction(download_action)

        save_as_action = QAction("另存为...", self)
        menu.addAction(save_as_action)

        select_download_action = QAction("选择结果下载", self)
        menu.addAction(select_download_action)

        open_dir_action = QAction("打开本地下载目录", self)
        menu.addAction(open_dir_action)

        view_detail_action = QAction("查看作业详情", self)
        menu.addAction(view_detail_action)

        menu.addSeparator()

        filter_failed_action = QAction("筛选失败帧", self)
        menu.addAction(filter_failed_action)

        add_note_action = QAction("添加备注", self)
        menu.addAction(add_note_action)

        # Submenu for copy
        copy_menu = QMenu("复制", self)
        copy_menu.setStyleSheet(menu.styleSheet())
        copy_menu.addAction(QAction("复制作业ID", self))
        copy_menu.addAction(QAction("复制场景名", self))
        copy_menu.addAction(QAction("复制帧范围", self))
        menu.addMenu(copy_menu)

        menu.addSeparator()

        delete_action = QAction("删除作业", self)
        menu.addAction(delete_action)

        # Connect signals
        refresh_action.triggered.connect(self._refresh_jobs)
        start_action.triggered.connect(self._start_job)
        full_speed_action.triggered.connect(self._full_speed_render)
        stop_action.triggered.connect(self._stop_job)
        resubmit_action.triggered.connect(self._resubmit_job)
        modify_level_action.triggered.connect(self._modify_job_level)
        download_action.triggered.connect(self._start_download)
        save_as_action.triggered.connect(self._save_as)
        select_download_action.triggered.connect(self._select_download)
        open_dir_action.triggered.connect(self._open_download_dir)
        view_detail_action.triggered.connect(self._view_job_detail)
        filter_failed_action.triggered.connect(self._filter_failed_frames)
        add_note_action.triggered.connect(self._add_note)
        delete_action.triggered.connect(self._delete_job)

        # Show menu
        menu.exec(self.data_table.table.viewport().mapToGlobal(position))

    def _refresh_jobs(self) -> None:
        """Refresh job list."""
        print("Refreshing job list...")
        # In real app: reload data from API

    def _start_job(self) -> None:
        """Start selected job."""
        selected = self.data_table.get_selected_rows()
        if selected:
            print(f"Starting job: {selected[0].get('job_id')}")
            # In real app: call API to start job

    def _full_speed_render(self) -> None:
        """Switch to full speed rendering."""
        selected = self.data_table.get_selected_rows()
        if selected:
            print(f"Full speed render: {selected[0].get('job_id')}")

    def _stop_job(self) -> None:
        """Stop selected job."""
        selected = self.data_table.get_selected_rows()
        if selected:
            print(f"Stopping job: {selected[0].get('job_id')}")

    def _resubmit_job(self) -> None:
        """Resubmit selected job."""
        selected = self.data_table.get_selected_rows()
        if selected:
            print(f"Resubmitting job: {selected[0].get('job_id')}")

    def _modify_job_level(self) -> None:
        """Modify job priority level."""
        selected = self.data_table.get_selected_rows()
        if selected:
            print(f"Modifying job level: {selected[0].get('job_id')}")

    def _start_download(self) -> None:
        """Start downloading job results."""
        selected = self.data_table.get_selected_rows()
        if selected:
            print(f"Starting download: {selected[0].get('job_id')}")

    def _save_as(self) -> None:
        """Save job results to custom location."""
        from PyQt6.QtWidgets import QFileDialog

        directory = QFileDialog.getExistingDirectory(
            self, "选择保存位置", ""
        )
        if directory:
            print(f"Saving to: {directory}")

    def _select_download(self) -> None:
        """Select specific frames to download."""
        selected = self.data_table.get_selected_rows()
        if selected:
            print(f"Select frames for download: {selected[0].get('job_id')}")

    def _open_download_dir(self) -> None:
        """Open download directory."""
        import subprocess
        import sys

        # Default download path
        download_path = "C:/RenderFarm/Download" if sys.platform == "win32" else "~/RenderFarm/Download"
        print(f"Opening directory: {download_path}")

        # Open in file explorer
        if sys.platform == "win32":
            subprocess.Popen(f'explorer "{download_path}"')
        elif sys.platform == "darwin":
            subprocess.Popen(["open", download_path])
        else:
            subprocess.Popen(["xdg-open", download_path])

    def _view_job_detail(self) -> None:
        """View job detail dialog."""
        from src.views.dialogs.job_detail_dialog import JobDetailDialog

        selected = self.data_table.get_selected_rows()
        if selected:
            dialog = JobDetailDialog(selected[0], self)
            dialog.exec()

    def _filter_failed_frames(self) -> None:
        """Filter to show only failed frames."""
        print("Filtering failed frames...")

    def _add_note(self) -> None:
        """Add note to job."""
        from PyQt6.QtWidgets import QInputDialog

        text, ok = QInputDialog.getText(self, "添加备注", "备注内容:")
        if ok and text:
            print(f"Adding note: {text}")

    def _delete_job(self) -> None:
        """Delete selected job."""
        selected = self.data_table.get_selected_rows()
        if selected:
            print(f"Delete job: {selected[0]}")
            # TODO: Show confirmation dialog and delete
