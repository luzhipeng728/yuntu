"""Plugin configuration add/edit dialog."""

from typing import Optional

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QDialog,
    QFileDialog,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class PluginConfigDialog(QDialog):
    """
    Dialog for adding or editing plugin configuration.

    Features:
    - Configuration name input
    - Render system selection
    - Render software selection
    - Plugin name selection
    - Plugin version selection (dual list transfer)
    - Render layer selection
    - Project path configuration
    """

    def __init__(self, parent: Optional[QWidget] = None) -> None:
        """
        Initialize plugin config dialog.

        Args:
            parent: Parent widget
        """
        super().__init__(parent)

        self.setWindowTitle("插件配置")
        self.setMinimumSize(800, 700)
        self.setStyleSheet("""
            QDialog {
                background-color: #0a0a0a;
            }
        """)

        self._setup_ui()

    def _setup_ui(self) -> None:
        """Setup dialog UI."""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)

        # Header
        self._create_header(layout)

        # Configuration name
        self._create_field(layout, "配置名称", "*", is_required=True)

        # Render system
        self._create_dropdown_field(layout, "渲染系统", "*", ["Windows", "Linux"], is_required=True)

        # Render software
        self._create_dropdown_field(layout, "渲染软件", "*", ["Maya 2026", "Maya 2025", "Maya 2024"], is_required=True)

        # Plugin name
        self._create_dropdown_field(layout, "插件名称", "", ["mgear", "mtoa", "redshift"], is_required=False)

        # Plugin version selector
        self._create_plugin_version_selector(layout)

        # Render layer selection
        self._create_dropdown_field(layout, "选择渲染层方式", "", ["Render Layer", "All Layers"], is_required=False)

        # Render layer default checkbox
        self._create_checkbox_field(layout, "渲染层灯光设置", "每个渲染层默认包含所有灯光")

        # Project path
        self._create_path_field(layout, "工程路径", "请选择工程路径")

        # Output path note
        note_label = QLabel("*场景中若使用相对路径，则必须选择工程路径")
        note_label.setStyleSheet("color: #888; font-size: 11px;")
        layout.addWidget(note_label)

        # Output type
        self._create_path_field(layout, "输出文件保存路径", "请选择输出目录")

        layout.addStretch()

        # Action buttons
        self._create_action_buttons(layout)

    def _create_header(self, layout: QVBoxLayout) -> None:
        """Create dialog header."""
        header_layout = QHBoxLayout()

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

        layout.addLayout(header_layout)

    def _create_field(self, layout: QVBoxLayout, label: str, suffix: str = "", is_required: bool = False) -> QLineEdit:
        """Create a text input field."""
        field_layout = QHBoxLayout()

        # Label
        label_widget = QLabel(label)
        if is_required:
            label_widget.setText(f"<span style='color: red;'>{suffix}</span>{label}")
        label_widget.setFixedWidth(140)
        label_widget.setStyleSheet("color: #f0f0f0; font-size: 13px;")
        field_layout.addWidget(label_widget)

        # Input
        input_field = QLineEdit()
        input_field.setPlaceholderText(f"请输入{label}")
        input_field.setStyleSheet("""
            QLineEdit {
                background-color: #1a1a1a;
                border: 1px solid #2a2a2a;
                color: #f0f0f0;
                padding: 8px 12px;
                border-radius: 4px;
            }
            QLineEdit:focus {
                border-color: #00d4aa;
            }
        """)
        field_layout.addWidget(input_field)

        layout.addLayout(field_layout)
        return input_field

    def _create_dropdown_field(self, layout: QVBoxLayout, label: str, suffix: str, options: list, is_required: bool = False) -> QComboBox:
        """Create a dropdown field."""
        field_layout = QHBoxLayout()

        # Label
        label_widget = QLabel(label)
        if is_required:
            label_widget.setText(f"<span style='color: red;'>{suffix}</span>{label}")
        label_widget.setFixedWidth(140)
        label_widget.setStyleSheet("color: #f0f0f0; font-size: 13px;")
        field_layout.addWidget(label_widget)

        # Dropdown
        dropdown = QComboBox()
        dropdown.addItems(options)
        dropdown.setStyleSheet("""
            QComboBox {
                background-color: #1a1a1a;
                border: 1px solid #2a2a2a;
                color: #f0f0f0;
                padding: 8px 12px;
                border-radius: 4px;
            }
            QComboBox:focus {
                border-color: #00d4aa;
            }
            QComboBox::drop-down {
                border: none;
            }
            QComboBox::down-arrow {
                image: url(down_arrow.png);
            }
        """)
        field_layout.addWidget(dropdown)

        layout.addLayout(field_layout)
        return dropdown

    def _create_plugin_version_selector(self, layout: QVBoxLayout) -> None:
        """Create plugin version selector with dual list."""
        field_layout = QVBoxLayout()

        # Label
        label_widget = QLabel("每个插件只能选择一个版本")
        label_widget.setStyleSheet("color: #888; font-size: 12px;")
        field_layout.addWidget(label_widget)

        # Dual list layout
        list_layout = QHBoxLayout()

        # Available versions
        available_widget = QWidget()
        available_layout = QVBoxLayout(available_widget)
        available_layout.setContentsMargins(0, 0, 0, 0)

        available_label = QLabel("插件版本")
        available_label.setStyleSheet("color: #f0f0f0; font-size: 13px;")
        available_layout.addWidget(available_label)

        self.available_list = QListWidget()
        self.available_list.addItems(["mgear 5.0.7"])
        self.available_list.setStyleSheet("""
            QListWidget {
                background-color: #1a1a1a;
                border: 1px solid #2a2a2a;
                color: #f0f0f0;
                padding: 5px;
            }
            QListWidget::item {
                padding: 8px;
            }
            QListWidget::item:selected {
                background-color: #00d4aa30;
                color: #00d4aa;
            }
        """)
        available_layout.addWidget(self.available_list)

        list_layout.addWidget(available_widget)

        # Transfer buttons
        button_layout = QVBoxLayout()
        button_layout.addStretch()

        transfer_btn = QPushButton(">")
        transfer_btn.setFixedSize(40, 40)
        transfer_btn.setStyleSheet("""
            QPushButton {
                background-color: #2a2a2a;
                border: 1px solid #3a3a3a;
                color: #f0f0f0;
                border-radius: 20px;
                font-size: 18px;
            }
            QPushButton:hover {
                background-color: #00d4aa;
            }
        """)
        button_layout.addWidget(transfer_btn)

        button_layout.addStretch()
        list_layout.addLayout(button_layout)

        # Selected versions
        selected_widget = QWidget()
        selected_layout = QVBoxLayout(selected_widget)
        selected_layout.setContentsMargins(0, 0, 0, 0)

        selected_label_layout = QHBoxLayout()
        selected_label = QLabel("已配置")
        selected_label.setStyleSheet("color: #f0f0f0; font-size: 13px;")
        selected_label_layout.addWidget(selected_label)
        selected_label_layout.addStretch()

        delete_btn = QPushButton("🗑")
        delete_btn.setStyleSheet("""
            QPushButton {
                background: transparent;
                border: none;
                color: #808080;
                font-size: 16px;
            }
            QPushButton:hover {
                color: #f0f0f0;
            }
        """)
        selected_label_layout.addWidget(delete_btn)
        selected_layout.addLayout(selected_label_layout)

        self.selected_list = QListWidget()
        self.selected_list.setStyleSheet("""
            QListWidget {
                background-color: #1a1a1a;
                border: 1px solid #2a2a2a;
                color: #f0f0f0;
                padding: 5px;
            }
            QListWidget::item {
                padding: 8px;
            }
            QListWidget::item:selected {
                background-color: #00d4aa30;
                color: #00d4aa;
            }
        """)
        selected_layout.addWidget(self.selected_list)

        list_layout.addWidget(selected_widget)

        field_layout.addLayout(list_layout)
        layout.addLayout(field_layout)

    def _create_checkbox_field(self, layout: QVBoxLayout, label: str, text: str) -> QCheckBox:
        """Create a checkbox field."""
        field_layout = QHBoxLayout()

        # Label
        label_widget = QLabel(label)
        label_widget.setFixedWidth(140)
        label_widget.setStyleSheet("color: #f0f0f0; font-size: 13px;")
        field_layout.addWidget(label_widget)

        # Checkbox
        checkbox = QCheckBox(text)
        checkbox.setStyleSheet("""
            QCheckBox {
                color: #f0f0f0;
                spacing: 8px;
            }
            QCheckBox::indicator {
                width: 18px;
                height: 18px;
                border: 1px solid #2a2a2a;
                background-color: #1a1a1a;
                border-radius: 3px;
            }
            QCheckBox::indicator:checked {
                background-color: #00d4aa;
                border-color: #00d4aa;
            }
        """)
        field_layout.addWidget(checkbox)

        layout.addLayout(field_layout)
        return checkbox

    def _create_path_field(self, layout: QVBoxLayout, label: str, placeholder: str) -> QLineEdit:
        """Create a path field with browse button."""
        field_layout = QHBoxLayout()

        # Label
        label_widget = QLabel(label)
        label_widget.setFixedWidth(140)
        label_widget.setStyleSheet("color: #f0f0f0; font-size: 13px;")
        field_layout.addWidget(label_widget)

        # Input
        path_input = QLineEdit()
        path_input.setPlaceholderText(placeholder)
        path_input.setStyleSheet("""
            QLineEdit {
                background-color: #1a1a1a;
                border: 1px solid #2a2a2a;
                color: #f0f0f0;
                padding: 8px 12px;
                border-radius: 4px;
            }
        """)
        field_layout.addWidget(path_input)

        # Browse button
        browse_btn = QPushButton("📁")
        browse_btn.setFixedSize(40, 36)
        browse_btn.setStyleSheet("""
            QPushButton {
                background-color: #2a2a2a;
                border: 1px solid #3a3a3a;
                border-radius: 4px;
                font-size: 16px;
            }
            QPushButton:hover {
                background-color: #3a3a3a;
            }
        """)
        browse_btn.clicked.connect(lambda: self._browse_path(path_input))
        field_layout.addWidget(browse_btn)

        layout.addLayout(field_layout)
        return path_input

    def _browse_path(self, input_field: QLineEdit) -> None:
        """Open file browser for path selection."""
        path = QFileDialog.getExistingDirectory(self, "选择目录")
        if path:
            input_field.setText(path)

    def _create_action_buttons(self, layout: QVBoxLayout) -> None:
        """Create action buttons."""
        button_layout = QHBoxLayout()
        button_layout.addStretch()

        # Cancel button
        cancel_btn = QPushButton("取消")
        cancel_btn.setFixedSize(120, 40)
        cancel_btn.setStyleSheet("""
            QPushButton {
                background-color: #2a2a2a;
                border: 1px solid #3a3a3a;
                color: #f0f0f0;
                border-radius: 4px;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #3a3a3a;
            }
        """)
        cancel_btn.clicked.connect(self.reject)
        button_layout.addWidget(cancel_btn)

        # Save button
        save_btn = QPushButton("保存")
        save_btn.setFixedSize(120, 40)
        save_btn.setStyleSheet("""
            QPushButton {
                background-color: #00d4aa;
                border: none;
                color: white;
                border-radius: 4px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #00b894;
            }
        """)
        save_btn.clicked.connect(self.accept)
        button_layout.addWidget(save_btn)

        layout.addLayout(button_layout)
