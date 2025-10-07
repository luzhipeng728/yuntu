"""Dropdown component for selection."""

from typing import Any, Dict, List, Optional

from PyQt6.QtCore import pyqtSignal
from PyQt6.QtWidgets import QComboBox, QHBoxLayout, QLabel, QVBoxLayout, QWidget


class Dropdown(QWidget):
    """
    Reusable dropdown component.

    Features:
    - Label and dropdown combo
    - Dynamic option loading
    - Custom value mapping
    - Change notifications
    """

    # Signals
    valueChanged = pyqtSignal(object)  # selected_value
    indexChanged = pyqtSignal(int)  # selected_index

    def __init__(
        self,
        label: str = "",
        options: Optional[List[Dict[str, Any]]] = None,
        default_index: int = -1,
        label_position: str = "left",
        parent: Optional[QWidget] = None,
    ) -> None:
        """
        Initialize dropdown.

        Args:
            label: Label text.
            options: List of option dicts with 'label' and 'value' keys.
            default_index: Default selected index.
            label_position: Label position ('left', 'top').
            parent: Parent widget.
        """
        super().__init__(parent)

        self.label_text = label
        self.options = options or []
        self.default_index = default_index
        self.label_position = label_position

        self._init_ui()

    def _init_ui(self) -> None:
        """Initialize UI components."""
        if self.label_position == "top":
            layout = QVBoxLayout(self)
        else:
            layout = QHBoxLayout(self)

        layout.setContentsMargins(0, 0, 0, 0)

        # Label
        if self.label_text:
            self.label = QLabel(self.label_text)
            layout.addWidget(self.label)

        # Dropdown
        self.combo = QComboBox()
        self.combo.currentIndexChanged.connect(self._on_index_changed)
        layout.addWidget(self.combo)

        # Set options
        if self.options:
            self.set_options(self.options)

        # Set default
        if self.default_index >= 0:
            self.combo.setCurrentIndex(self.default_index)

    def set_options(self, options: List[Dict[str, Any]]) -> None:
        """
        Set dropdown options.

        Args:
            options: List of option dicts with 'label' and 'value' keys.
        """
        self.options = options
        self.combo.clear()

        for option in options:
            label = option.get("label", "")
            value = option.get("value")
            self.combo.addItem(label, userData=value)

    def add_option(self, label: str, value: Any) -> None:
        """
        Add a single option.

        Args:
            label: Display label.
            value: Option value.
        """
        self.options.append({"label": label, "value": value})
        self.combo.addItem(label, userData=value)

    def get_value(self) -> Any:
        """
        Get selected value.

        Returns:
            Selected value or None.
        """
        return self.combo.currentData()

    def get_index(self) -> int:
        """
        Get selected index.

        Returns:
            Selected index.
        """
        return self.combo.currentIndex()

    def get_text(self) -> str:
        """
        Get selected text.

        Returns:
            Selected text.
        """
        return self.combo.currentText()

    def set_value(self, value: Any) -> None:
        """
        Set selected value.

        Args:
            value: Value to select.
        """
        for i in range(self.combo.count()):
            if self.combo.itemData(i) == value:
                self.combo.setCurrentIndex(i)
                break

    def set_index(self, index: int) -> None:
        """
        Set selected index.

        Args:
            index: Index to select.
        """
        if 0 <= index < self.combo.count():
            self.combo.setCurrentIndex(index)

    def clear(self) -> None:
        """Clear all options."""
        self.options = []
        self.combo.clear()

    def set_enabled(self, enabled: bool) -> None:
        """
        Enable/disable dropdown.

        Args:
            enabled: Enable state.
        """
        self.combo.setEnabled(enabled)

    def _on_index_changed(self, index: int) -> None:
        """Handle index change."""
        value = self.combo.currentData()
        self.indexChanged.emit(index)
        self.valueChanged.emit(value)
