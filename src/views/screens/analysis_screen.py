"""Analysis screen for scene file analysis."""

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
from src.views.components.search_bar import SearchBar


class AnalysisScreen(BaseView):
    """
    Analysis screen for scene file analysis.

    Features:
    - Scene file drag and drop upload
    - Analysis task list
    - Search functionality
    - Empty state with upload prompt
    """

    def __init__(self, parent: Optional[QWidget] = None, router=None) -> None:
        """
        Initialize analysis screen.

        Args:
            parent: Parent widget.
            router: Router instance for navigation.
        """
        self.router = router
        super().__init__(parent)

    def on_init(self) -> None:
        """Initialize screen UI."""
        self.setObjectName("analysisScreen")

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Tab navigation with search
        self._create_tab_navigation(main_layout)

        # Data table or drop zone
        self._create_content_area(main_layout)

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
            btn.setIcon(IconHelper.get_icon(icon_name, 18, "#00d4aa" if tab_id == "analysis" else "#888"))
            if tab_id == "analysis":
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
        self.search_bar = SearchBar(placeholder="搜索 场景名")
        self.search_bar.setFixedWidth(250)
        tab_layout.addWidget(self.search_bar)

        layout.addWidget(tab_widget)

    def _create_content_area(self, layout: QVBoxLayout) -> None:
        """Create content area with table or drop zone."""
        # Define columns
        columns = [
            {"key": "scene_name", "label": "场景名", "width": 250},
            {"key": "project", "label": "项目", "width": 150},
            {"key": "creator", "label": "制作人", "width": 120},
            {"key": "start_time", "label": "开始时间", "width": 180},
            {"key": "status", "label": "分析状态", "width": 120},
            {"key": "actions", "label": "操作", "width": 150},
        ]

        self.data_table = DataTable(columns=columns, selectable=True)

        # Drop zone
        self.drop_zone = self._create_drop_zone()

        # Initially show drop zone
        self.data_table.setVisible(False)
        self.drop_zone.setVisible(True)

        # Enable drag and drop
        self.setAcceptDrops(True)

        layout.addWidget(self.data_table, 1)
        layout.addWidget(self.drop_zone, 1)

    def _create_drop_zone(self) -> QWidget:
        """Create file drop zone."""
        drop_widget = QWidget()
        drop_widget.setObjectName("dropZone")
        drop_widget.setStyleSheet(
            """
            #dropZone {
                background-color: #1a1a1a;
            }
            """
        )

        drop_layout = QVBoxLayout(drop_widget)
        drop_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Folder icon (using emoji as placeholder)
        icon_label = QLabel("📁")
        icon_label.setStyleSheet("font-size: 64px;")
        icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        drop_layout.addWidget(icon_label)

        # Drop text
        text_label = QLabel("将电脑里的场景文件拖拽到此区域")
        text_label.setStyleSheet("color: #888; font-size: 16px; margin-top: 20px;")
        text_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        drop_layout.addWidget(text_label)

        return drop_widget

    def dragEnterEvent(self, event) -> None:
        """Handle drag enter event."""
        if event.mimeData().hasUrls():
            event.acceptProposedAction()
            # Add visual feedback
            self.drop_zone.setStyleSheet(
                """
                #dropZone {
                    background-color: rgba(0, 212, 170, 0.1);
                    border: 2px dashed #00d4aa;
                }
                """
            )

    def dragLeaveEvent(self, event) -> None:
        """Handle drag leave event."""
        # Remove visual feedback
        self.drop_zone.setStyleSheet(
            """
            #dropZone {
                background-color: #1a1a1a;
            }
            """
        )

    def dropEvent(self, event) -> None:
        """Handle drop event."""
        files = [url.toLocalFile() for url in event.mimeData().urls()]
        print(f"Files dropped: {files}")

        # Remove visual feedback
        self.drop_zone.setStyleSheet(
            """
            #dropZone {
                background-color: #1a1a1a;
            }
            """
        )

        # TODO: Process dropped files for analysis
        event.acceptProposedAction()

    def set_analysis_data(self, data: list) -> None:
        """
        Set analysis data.

        Args:
            data: List of analysis data.
        """
        if data:
            self.data_table.set_data(data)
            self.data_table.setVisible(True)
            self.drop_zone.setVisible(False)
        else:
            self.data_table.setVisible(False)
            self.drop_zone.setVisible(True)
