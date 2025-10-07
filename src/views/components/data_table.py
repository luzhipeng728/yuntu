"""Data table component for displaying tabular data."""

from typing import Any, Callable, Dict, List, Optional

from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import (
    QCheckBox,
    QHBoxLayout,
    QHeaderView,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)


class DataTable(QWidget):
    """
    Reusable data table component.

    Features:
    - Column configuration
    - Row selection
    - Sorting support
    - Custom cell rendering
    - Action buttons per row
    """

    # Signals
    rowClicked = pyqtSignal(int, dict)  # row_index, row_data
    rowDoubleClicked = pyqtSignal(int, dict)
    selectionChanged = pyqtSignal(list)  # selected_rows

    def __init__(
        self,
        columns: List[Dict[str, Any]],
        selectable: bool = True,
        multi_select: bool = False,
        parent: Optional[QWidget] = None,
    ) -> None:
        """
        Initialize data table.

        Args:
            columns: Column configuration list.
                Each dict should have: key, label, width (optional), formatter (optional)
            selectable: Enable row selection.
            multi_select: Enable multiple row selection.
            parent: Parent widget.
        """
        super().__init__(parent)

        self.columns = columns
        self.selectable = selectable
        self.multi_select = multi_select
        self.data: List[Dict[str, Any]] = []

        self._init_ui()

    def _init_ui(self) -> None:
        """Initialize UI components."""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        # Create table
        self.table = QTableWidget()
        self.table.setColumnCount(len(self.columns))

        # Set headers
        headers = [col["label"] for col in self.columns]
        self.table.setHorizontalHeaderLabels(headers)

        # Configure table
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.verticalHeader().setVisible(False)
        self.table.setAlternatingRowColors(False)  # No alternating colors
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)

        if self.multi_select:
            self.table.setSelectionMode(QTableWidget.SelectionMode.MultiSelection)
        else:
            self.table.setSelectionMode(QTableWidget.SelectionMode.SingleSelection)

        # Set column widths
        for i, col in enumerate(self.columns):
            if "width" in col:
                self.table.setColumnWidth(i, col["width"])

        # Enable sorting
        self.table.setSortingEnabled(True)

        # Set row height
        self.table.verticalHeader().setDefaultSectionSize(36)  # Compact rows

        # Connect signals
        self.table.cellClicked.connect(self._on_cell_clicked)
        self.table.cellDoubleClicked.connect(self._on_cell_double_clicked)
        self.table.itemSelectionChanged.connect(self._on_selection_changed)

        layout.addWidget(self.table)

    def set_data(self, data: List[Dict[str, Any]]) -> None:
        """
        Set table data.

        Args:
            data: List of row data dictionaries.
        """
        self.data = data
        self.table.setRowCount(len(data))

        for row_idx, row_data in enumerate(data):
            for col_idx, col in enumerate(self.columns):
                key = col["key"]
                value = row_data.get(key, "")

                # Apply formatter if provided
                if "formatter" in col and col["formatter"]:
                    formatted = col["formatter"](value)

                    # Check if formatter returns a widget
                    if isinstance(formatted, QWidget):
                        self.table.setCellWidget(row_idx, col_idx, formatted)
                        continue
                    else:
                        value = formatted

                # Create table item
                item = QTableWidgetItem(str(value))
                item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)  # Read-only

                self.table.setItem(row_idx, col_idx, item)

    def get_selected_rows(self) -> List[Dict[str, Any]]:
        """
        Get selected row data.

        Returns:
            List of selected row data dictionaries.
        """
        selected_rows = []
        selected_indices = set()

        for item in self.table.selectedItems():
            row_idx = item.row()
            if row_idx not in selected_indices:
                selected_indices.add(row_idx)
                if row_idx < len(self.data):
                    selected_rows.append(self.data[row_idx])

        return selected_rows

    def clear(self) -> None:
        """Clear table data."""
        self.data = []
        self.table.setRowCount(0)

    def _on_cell_clicked(self, row: int, col: int) -> None:
        """Handle cell click."""
        if row < len(self.data):
            self.rowClicked.emit(row, self.data[row])

    def _on_cell_double_clicked(self, row: int, col: int) -> None:
        """Handle cell double click."""
        if row < len(self.data):
            self.rowDoubleClicked.emit(row, self.data[row])

    def _on_selection_changed(self) -> None:
        """Handle selection change."""
        selected_rows = self.get_selected_rows()
        self.selectionChanged.emit(selected_rows)

    def update_row(self, row_idx: int, row_data: Dict[str, Any]) -> None:
        """
        Update specific row data.

        Args:
            row_idx: Row index.
            row_data: New row data.
        """
        if row_idx >= len(self.data):
            return

        self.data[row_idx] = row_data

        for col_idx, col in enumerate(self.columns):
            key = col["key"]
            value = row_data.get(key, "")

            if "formatter" in col and col["formatter"]:
                value = col["formatter"](value)

            item = QTableWidgetItem(str(value))
            item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)
            self.table.setItem(row_idx, col_idx, item)

    def set_row_style(self, row_idx: int, style: str) -> None:
        """
        Set custom style for a row.

        Args:
            row_idx: Row index.
            style: QSS style string.
        """
        for col_idx in range(self.table.columnCount()):
            item = self.table.item(row_idx, col_idx)
            if item:
                item.setData(Qt.ItemDataRole.UserRole, style)
