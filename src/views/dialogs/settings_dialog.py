"""Settings dialog for application configuration."""

from typing import Optional

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QDialog,
    QHBoxLayout,
    QLabel,
    QListWidget,
    QListWidgetItem,
    QPushButton,
    QScrollArea,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
    QGridLayout,
    QFrame,
)

from src.views.dialogs.settings_panels import (
    GeneralSettingsPanel,
    NotificationSettingsPanel,
    DownloadSettingsPanel,
    NetworkSettingsPanel,
)
from src.utils.icon_helper import IconHelper


class SoftwareConfigCard(QFrame):
    """Software configuration card widget."""

    def __init__(
        self,
        config_name: str,
        software_name: str,
        plugin_name: str,
        is_default: bool = False,
        parent: Optional[QWidget] = None,
    ) -> None:
        """Initialize software config card."""
        super().__init__(parent)

        self.setObjectName("configCard")
        self.setStyleSheet(
            """
            #configCard {
                background-color: #2a2a2a;
                border: 1px solid #3a3a3a;
                border-radius: 8px;
                padding: 15px;
            }
            #configCard:hover {
                background-color: #333;
                border-color: #00d4aa;
            }
            """
        )

        layout = QVBoxLayout(self)
        layout.setSpacing(10)

        # Default badge and config name
        header_layout = QHBoxLayout()

        if is_default:
            default_badge = QLabel("默认")
            default_badge.setStyleSheet(
                """
                background-color: #00d4aa;
                color: white;
                padding: 2px 8px;
                border-radius: 3px;
                font-size: 11px;
                """
            )
            header_layout.addWidget(default_badge)

        header_layout.addStretch()
        layout.addLayout(header_layout)

        # Config name
        name_label = QLabel(config_name)
        name_label.setStyleSheet("font-size: 16px; font-weight: bold; color: #e0e0e0;")
        layout.addWidget(name_label)

        # Software name
        software_layout = QHBoxLayout()
        software_label = QLabel("软件名称")
        software_label.setStyleSheet("color: #888; font-size: 12px;")
        software_value = QLabel(software_name)
        software_value.setStyleSheet("color: #e0e0e0; font-size: 13px;")
        software_layout.addWidget(software_label)
        software_layout.addWidget(software_value)
        software_layout.addStretch()
        layout.addLayout(software_layout)

        # Plugin name
        plugin_layout = QHBoxLayout()
        plugin_label = QLabel("插件名称")
        plugin_label.setStyleSheet("color: #888; font-size: 12px;")
        plugin_value = QLabel(plugin_name)
        plugin_value.setStyleSheet("color: #e0e0e0; font-size: 13px;")
        plugin_layout.addWidget(plugin_label)
        plugin_layout.addWidget(plugin_value)
        plugin_layout.addStretch()
        layout.addLayout(plugin_layout)


class SoftwareConfigPanel(QWidget):
    """Software configuration panel."""

    def __init__(self, parent: Optional[QWidget] = None) -> None:
        """Initialize software config panel."""
        super().__init__(parent)

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Split view
        content_layout = QHBoxLayout()

        # Software list (left)
        self._create_software_list(content_layout)

        # Config cards (right)
        self._create_config_area(content_layout)

        main_layout.addLayout(content_layout)

    def _create_software_list(self, layout: QHBoxLayout) -> None:
        """Create software list."""
        list_widget = QListWidget()
        list_widget.setFixedWidth(200)
        list_widget.setStyleSheet(
            """
            QListWidget {
                background-color: #1a1a1a;
                border: none;
                border-right: 1px solid #2a2a2a;
                padding: 10px 0;
            }
            QListWidget::item {
                padding: 15px 20px;
                color: #888;
                border-left: 3px solid transparent;
            }
            QListWidget::item:selected {
                background-color: #2a2a2a;
                color: #00d4aa;
                border-left: 3px solid #00d4aa;
            }
            QListWidget::item:hover {
                background-color: #252525;
            }
            """
        )

        software_items = [
            ("Maya", "M"),
            ("3ds Max", ""),
            ("Houdini", ""),
            ("Cinema 4D", ""),
            ("Blender", ""),
            ("Unreal Engine", ""),
        ]

        for name, icon in software_items:
            item = QListWidgetItem(f"{icon} {name}" if icon else name)
            list_widget.addItem(item)

        list_widget.setCurrentRow(0)
        layout.addWidget(list_widget)

    def _create_config_area(self, layout: QHBoxLayout) -> None:
        """Create configuration area."""
        config_widget = QWidget()
        config_layout = QVBoxLayout(config_widget)
        config_layout.setContentsMargins(30, 20, 30, 20)

        # Header
        header_layout = QHBoxLayout()

        header_text_layout = QVBoxLayout()
        title_label = QLabel("软件插件配置")
        title_label.setStyleSheet("font-size: 18px; font-weight: bold; color: #e0e0e0;")
        header_text_layout.addWidget(title_label)

        subtitle_label = QLabel("配置场景渲染使用的软件及插件")
        subtitle_label.setStyleSheet("color: #888; font-size: 13px;")
        header_text_layout.addWidget(subtitle_label)

        header_layout.addLayout(header_text_layout)
        header_layout.addStretch()

        # Add config button
        add_btn = QPushButton("+ 添加配置")
        add_btn.setStyleSheet(
            """
            QPushButton {
                background-color: #00d4aa;
                color: white;
                border: none;
                padding: 8px 20px;
                border-radius: 4px;
                font-size: 13px;
            }
            QPushButton:hover {
                background-color: #00b894;
            }
            """
        )
        add_btn.clicked.connect(self._show_plugin_config_dialog)
        header_layout.addWidget(add_btn)

        config_layout.addLayout(header_layout)
        config_layout.addSpacing(20)

        # Scroll area for config cards
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setStyleSheet(
            """
            QScrollArea {
                border: none;
                background-color: transparent;
            }
            """
        )

        # Cards container
        cards_widget = QWidget()
        cards_layout = QGridLayout(cards_widget)
        cards_layout.setSpacing(15)

        # Sample config cards
        configs = [
            ("aaa", "Maya 2025", "mtoa 5.5.4", True),
            ("YTKJ_Ice", "Maya 2025", "redshift 2025.6.0", False),
            ("YTKJ_Wolf", "Maya 2025", "mtoa 5.5.4", False),
            ("lang-test2-linux", "Maya 2024", "mtoa 5.4.8", False),
            ("wolf-tets1", "Maya 2025", "mtoa 5.5.4", False),
        ]

        row, col = 0, 0
        for config_name, software, plugin, is_default in configs:
            card = SoftwareConfigCard(config_name, software, plugin, is_default)
            cards_layout.addWidget(card, row, col)

            col += 1
            if col >= 2:  # 2 columns
                col = 0
                row += 1

        cards_layout.setRowStretch(row + 1, 1)
        scroll_area.setWidget(cards_widget)

        config_layout.addWidget(scroll_area)
        layout.addWidget(config_widget, 1)

    def _show_plugin_config_dialog(self) -> None:
        """Show plugin configuration dialog."""
        from src.views.dialogs.plugin_config_dialog import PluginConfigDialog

        dialog = PluginConfigDialog(self)
        if dialog.exec():
            print("Plugin configuration saved")


class SettingsDialog(QDialog):
    """
    Settings dialog.

    Features:
    - Multiple settings categories
    - Software configuration
    - Plugin management
    - Render settings
    - Download settings
    """

    def __init__(self, parent: Optional[QWidget] = None) -> None:
        """Initialize settings dialog."""
        super().__init__(parent)

        self.setWindowTitle("系统设置")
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

        # Content
        content_layout = QHBoxLayout()

        # Settings menu (left sidebar)
        self._create_settings_menu(content_layout)

        # Settings panels (stacked)
        self._create_settings_panels(content_layout)

        main_layout.addLayout(content_layout, 1)

    def _create_header(self, layout: QVBoxLayout) -> None:
        """Create header."""
        header = QWidget()
        header.setStyleSheet("background-color: #1a1a1a; border-bottom: 1px solid #2a2a2a;")
        header_layout = QHBoxLayout(header)
        header_layout.setContentsMargins(20, 15, 20, 15)

        title = QLabel("系统设置")
        title.setStyleSheet("font-size: 16px; font-weight: bold;")
        header_layout.addWidget(title)

        header_layout.addStretch()

        close_btn = QPushButton("✕")
        close_btn.setStyleSheet(
            """
            QPushButton {
                background: transparent;
                border: none;
                color: #888;
                font-size: 24px;
                padding: 5px 10px;
            }
            QPushButton:hover {
                color: #fff;
            }
            """
        )
        close_btn.clicked.connect(self.close)
        header_layout.addWidget(close_btn)

        layout.addWidget(header)

    def _create_settings_menu(self, layout: QHBoxLayout) -> None:
        """Create settings menu."""
        menu_widget = QListWidget()
        menu_widget.setFixedWidth(220)
        menu_widget.setStyleSheet(
            """
            QListWidget {
                background-color: #1a1a1a;
                border: none;
                border-right: 1px solid #2a2a2a;
                padding: 10px 0;
            }
            QListWidget::item {
                padding: 15px 20px;
                color: #888;
                border-left: 3px solid transparent;
            }
            QListWidget::item:selected {
                background-color: #2a2a2a;
                color: #00d4aa;
                border-left: 3px solid #00d4aa;
            }
            QListWidget::item:hover {
                background-color: #252525;
            }
            """
        )

        menu_items = [
            ("gear", "通用设置"),
            ("render", "软件插件配置"),
            ("settings", "插件管理"),
            ("sync", "渲染设置"),
            ("download", "下载设置"),
            ("wifi", "网络设置"),
            ("calendar", "计划任务"),
            ("advanced", "高级设置"),
        ]

        for icon_name, item_text in menu_items:
            item = QListWidgetItem(f"  {item_text}")
            # Note: Icons would be better added through custom delegate
            menu_widget.addItem(item)

        menu_widget.setCurrentRow(1)  # Select "软件插件配置"
        menu_widget.currentRowChanged.connect(self._on_menu_changed)

        layout.addWidget(menu_widget)

    def _create_settings_panels(self, layout: QHBoxLayout) -> None:
        """Create settings panels."""
        self.panels_stack = QStackedWidget()

        # Add panels
        self.panels_stack.addWidget(GeneralSettingsPanel())  # General settings
        self.panels_stack.addWidget(SoftwareConfigPanel())  # Software config
        self.panels_stack.addWidget(QLabel("插件管理"))  # Placeholder
        self.panels_stack.addWidget(QLabel("渲染设置"))  # Placeholder
        self.panels_stack.addWidget(DownloadSettingsPanel())  # Download settings
        self.panels_stack.addWidget(NetworkSettingsPanel())  # Network settings
        self.panels_stack.addWidget(QLabel("计划任务"))  # Placeholder
        self.panels_stack.addWidget(QLabel("高级设置"))  # Placeholder

        self.panels_stack.setCurrentIndex(1)  # Show software config

        layout.addWidget(self.panels_stack, 1)

    def _on_menu_changed(self, index: int) -> None:
        """Handle menu selection change."""
        self.panels_stack.setCurrentIndex(index)
