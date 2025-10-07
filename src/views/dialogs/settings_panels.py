"""Settings panels for different configuration categories."""

from typing import Optional

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QFileDialog,
    QFormLayout,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QSpinBox,
    QVBoxLayout,
    QWidget,
)


class GeneralSettingsPanel(QWidget):
    """General settings panel."""

    def __init__(self, parent: Optional[QWidget] = None) -> None:
        """Initialize general settings panel."""
        super().__init__(parent)
        self._setup_ui()

    def _setup_ui(self) -> None:
        """Setup UI."""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 20, 30, 20)
        layout.setSpacing(20)

        # Startup Settings
        startup_group = QGroupBox("启动设置")
        startup_group.setStyleSheet(
            """
            QGroupBox {
                color: #e0e0e0;
                font-size: 14px;
                font-weight: bold;
                border: 1px solid #3a3a3a;
                border-radius: 8px;
                margin-top: 10px;
                padding-top: 15px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
            }
            """
        )
        startup_layout = QVBoxLayout()
        startup_layout.setSpacing(10)

        auto_start_checkbox = QCheckBox("开机自动启动")
        auto_start_checkbox.setStyleSheet("color: #e0e0e0;")
        startup_layout.addWidget(auto_start_checkbox)

        auto_login_checkbox = QCheckBox("启动时自动登录")
        auto_login_checkbox.setStyleSheet("color: #e0e0e0;")
        startup_layout.addWidget(auto_login_checkbox)

        startup_group.setLayout(startup_layout)
        layout.addWidget(startup_group)

        # Tray Settings
        tray_group = QGroupBox("托盘设置")
        tray_group.setStyleSheet(startup_group.styleSheet())
        tray_layout = QVBoxLayout()
        tray_layout.setSpacing(10)

        minimize_to_tray = QCheckBox("最小化到托盘")
        minimize_to_tray.setStyleSheet("color: #e0e0e0;")
        minimize_to_tray.setChecked(True)
        tray_layout.addWidget(minimize_to_tray)

        show_tray_icon = QCheckBox("托盘图标显示状态")
        show_tray_icon.setStyleSheet("color: #e0e0e0;")
        show_tray_icon.setChecked(True)
        tray_layout.addWidget(show_tray_icon)

        tray_group.setLayout(tray_layout)
        layout.addWidget(tray_group)

        # Cache Settings
        cache_group = QGroupBox("缓存设置")
        cache_group.setStyleSheet(startup_group.styleSheet())
        cache_layout = QFormLayout()
        cache_layout.setSpacing(15)

        cache_path_input = QLineEdit("C:/RenderFarm/Cache")
        cache_path_input.setStyleSheet(
            """
            QLineEdit {
                background-color: #2a2a2a;
                border: 1px solid #3a3a3a;
                border-radius: 4px;
                padding: 8px;
                color: #e0e0e0;
            }
            """
        )
        cache_path_layout = QHBoxLayout()
        cache_path_layout.addWidget(cache_path_input)

        browse_btn = QPushButton("浏览")
        browse_btn.setStyleSheet(
            """
            QPushButton {
                background-color: #3a3a3a;
                border: none;
                padding: 8px 15px;
                border-radius: 4px;
                color: #e0e0e0;
            }
            QPushButton:hover {
                background-color: #4a4a4a;
            }
            """
        )
        browse_btn.clicked.connect(
            lambda: self._browse_directory(cache_path_input)
        )
        cache_path_layout.addWidget(browse_btn)

        cache_path_label = QLabel("缓存路径")
        cache_path_label.setStyleSheet("color: #888;")
        cache_layout.addRow(cache_path_label, cache_path_layout)

        cache_size_spin = QSpinBox()
        cache_size_spin.setRange(1, 100)
        cache_size_spin.setValue(10)
        cache_size_spin.setSuffix(" GB")
        cache_size_spin.setStyleSheet(
            """
            QSpinBox {
                background-color: #2a2a2a;
                border: 1px solid #3a3a3a;
                border-radius: 4px;
                padding: 8px;
                color: #e0e0e0;
            }
            """
        )

        cache_size_label = QLabel("缓存大小上限")
        cache_size_label.setStyleSheet("color: #888;")
        cache_layout.addRow(cache_size_label, cache_size_spin)

        cache_group.setLayout(cache_layout)
        layout.addWidget(cache_group)

        layout.addStretch()

    def _browse_directory(self, line_edit: QLineEdit) -> None:
        """Browse for directory."""
        directory = QFileDialog.getExistingDirectory(
            self, "选择目录", line_edit.text()
        )
        if directory:
            line_edit.setText(directory)


class NotificationSettingsPanel(QWidget):
    """Notification settings panel."""

    def __init__(self, parent: Optional[QWidget] = None) -> None:
        """Initialize notification settings panel."""
        super().__init__(parent)
        self._setup_ui()

    def _setup_ui(self) -> None:
        """Setup UI."""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 20, 30, 20)
        layout.setSpacing(20)

        # Notification Settings
        notification_group = QGroupBox("通知设置")
        notification_group.setStyleSheet(
            """
            QGroupBox {
                color: #e0e0e0;
                font-size: 14px;
                font-weight: bold;
                border: 1px solid #3a3a3a;
                border-radius: 8px;
                margin-top: 10px;
                padding-top: 15px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
            }
            """
        )
        notification_layout = QVBoxLayout()
        notification_layout.setSpacing(10)

        enable_notifications = QCheckBox("通知开关（默认勾选）")
        enable_notifications.setStyleSheet("color: #e0e0e0;")
        enable_notifications.setChecked(True)
        notification_layout.addWidget(enable_notifications)

        notification_sound = QCheckBox("通知音效（默认勾选）")
        notification_sound.setStyleSheet("color: #e0e0e0;")
        notification_sound.setChecked(True)
        notification_layout.addWidget(notification_sound)

        notification_group.setLayout(notification_layout)
        layout.addWidget(notification_group)

        layout.addStretch()


class DownloadSettingsPanel(QWidget):
    """Download settings panel."""

    def __init__(self, parent: Optional[QWidget] = None) -> None:
        """Initialize download settings panel."""
        super().__init__(parent)
        self._setup_ui()

    def _setup_ui(self) -> None:
        """Setup UI."""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 20, 30, 20)
        layout.setSpacing(20)

        # Title
        title_label = QLabel("下载设置")
        title_label.setStyleSheet(
            "font-size: 18px; font-weight: bold; color: #e0e0e0;"
        )
        layout.addWidget(title_label)

        subtitle_label = QLabel("客户端下载设置项")
        subtitle_label.setStyleSheet("color: #888; font-size: 13px;")
        layout.addWidget(subtitle_label)

        layout.addSpacing(10)

        # Auto Download
        auto_download_group = QGroupBox("自动下载")
        auto_download_group.setStyleSheet(
            """
            QGroupBox {
                color: #e0e0e0;
                font-size: 14px;
                font-weight: bold;
                border: 1px solid #3a3a3a;
                border-radius: 8px;
                margin-top: 10px;
                padding-top: 15px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
            }
            """
        )
        auto_download_layout = QVBoxLayout()

        auto_download_checkbox = QCheckBox("提交后自动下载")
        auto_download_checkbox.setStyleSheet("color: #e0e0e0;")
        auto_download_checkbox.setChecked(True)
        auto_download_layout.addWidget(auto_download_checkbox)

        auto_download_group.setLayout(auto_download_layout)
        layout.addWidget(auto_download_group)

        # Default Download Path
        download_path_group = QGroupBox("默认下载路径")
        download_path_group.setStyleSheet(auto_download_group.styleSheet())
        download_path_layout = QVBoxLayout()
        download_path_layout.setSpacing(10)

        path_input = QLineEdit("C:/RenderFarm/Download")
        path_input.setStyleSheet(
            """
            QLineEdit {
                background-color: #2a2a2a;
                border: 1px solid #3a3a3a;
                border-radius: 4px;
                padding: 8px;
                color: #e0e0e0;
            }
            """
        )
        path_layout = QHBoxLayout()
        path_layout.addWidget(path_input)

        browse_btn = QPushButton("📁")
        browse_btn.setFixedSize(40, 32)
        browse_btn.setStyleSheet(
            """
            QPushButton {
                background-color: #3a3a3a;
                border: none;
                border-radius: 4px;
                font-size: 16px;
            }
            QPushButton:hover {
                background-color: #4a4a4a;
            }
            """
        )
        browse_btn.clicked.connect(lambda: self._browse_directory(path_input))
        path_layout.addWidget(browse_btn)

        download_path_layout.addLayout(path_layout)

        subfolder_checkbox = QCheckBox("给以下项目设置下载路径")
        subfolder_checkbox.setStyleSheet("color: #e0e0e0;")
        download_path_layout.addWidget(subfolder_checkbox)

        download_path_group.setLayout(download_path_layout)
        layout.addWidget(download_path_group)

        # Download Strategy
        strategy_group = QGroupBox("下载策略")
        strategy_group.setStyleSheet(auto_download_group.styleSheet())
        strategy_layout = QFormLayout()
        strategy_layout.setSpacing(15)

        strategy_combo = QComboBox()
        strategy_combo.addItems(
            ["默认原始出图路径结构", "按作业名称分类", "按日期分类"]
        )
        strategy_combo.setStyleSheet(
            """
            QComboBox {
                background-color: #2a2a2a;
                border: 1px solid #3a3a3a;
                border-radius: 4px;
                padding: 8px;
                color: #e0e0e0;
            }
            QComboBox::drop-down {
                border: none;
                width: 20px;
            }
            QComboBox::down-arrow {
                image: none;
                border-left: 4px solid transparent;
                border-right: 4px solid transparent;
                border-top: 6px solid #888;
                margin-right: 5px;
            }
            QComboBox QAbstractItemView {
                background-color: #2a2a2a;
                border: 1px solid #3a3a3a;
                selection-background-color: #00d4aa;
                color: #e0e0e0;
            }
            """
        )

        strategy_label = QLabel("")
        strategy_layout.addRow(strategy_label, strategy_combo)

        help_label = QLabel("说明")
        help_label.setStyleSheet("color: #00d4aa; font-size: 12px;")
        strategy_layout.addRow("", help_label)

        strategy_group.setLayout(strategy_layout)
        layout.addWidget(strategy_group)

        layout.addStretch()

    def _browse_directory(self, line_edit: QLineEdit) -> None:
        """Browse for directory."""
        directory = QFileDialog.getExistingDirectory(
            self, "选择目录", line_edit.text()
        )
        if directory:
            line_edit.setText(directory)


class NetworkSettingsPanel(QWidget):
    """Network settings panel."""

    def __init__(self, parent: Optional[QWidget] = None) -> None:
        """Initialize network settings panel."""
        super().__init__(parent)
        self._setup_ui()

    def _setup_ui(self) -> None:
        """Setup UI."""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 20, 30, 20)
        layout.setSpacing(20)

        # Title
        title_label = QLabel("网络设置")
        title_label.setStyleSheet(
            "font-size: 18px; font-weight: bold; color: #e0e0e0;"
        )
        layout.addWidget(title_label)

        # Upload/Download Speed Limit
        speed_group = QGroupBox("上传/下载速度限制")
        speed_group.setStyleSheet(
            """
            QGroupBox {
                color: #e0e0e0;
                font-size: 14px;
                font-weight: bold;
                border: 1px solid #3a3a3a;
                border-radius: 8px;
                margin-top: 10px;
                padding-top: 15px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
            }
            """
        )
        speed_layout = QFormLayout()
        speed_layout.setSpacing(15)

        upload_speed = QSpinBox()
        upload_speed.setRange(0, 1000)
        upload_speed.setValue(0)
        upload_speed.setSuffix(" MB/s")
        upload_speed.setStyleSheet(
            """
            QSpinBox {
                background-color: #2a2a2a;
                border: 1px solid #3a3a3a;
                border-radius: 4px;
                padding: 8px;
                color: #e0e0e0;
            }
            """
        )

        upload_label = QLabel("上传速度限制 (0 = 不限制)")
        upload_label.setStyleSheet("color: #888;")
        speed_layout.addRow(upload_label, upload_speed)

        download_speed = QSpinBox()
        download_speed.setRange(0, 1000)
        download_speed.setValue(0)
        download_speed.setSuffix(" MB/s")
        download_speed.setStyleSheet(upload_speed.styleSheet())

        download_label = QLabel("下载速度限制 (0 = 不限制)")
        download_label.setStyleSheet("color: #888;")
        speed_layout.addRow(download_label, download_speed)

        speed_group.setLayout(speed_layout)
        layout.addWidget(speed_group)

        layout.addStretch()
