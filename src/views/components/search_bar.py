"""Search bar component with filtering support."""

from typing import Optional

from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import QHBoxLayout, QLineEdit, QPushButton, QWidget


class SearchBar(QWidget):
    """
    Reusable search bar component.

    Features:
    - Text input with placeholder
    - Search button
    - Clear button
    - Real-time search (optional)
    """

    # Signals
    searchTriggered = pyqtSignal(str)  # search_text
    textChanged = pyqtSignal(str)  # text
    cleared = pyqtSignal()

    def __init__(
        self,
        placeholder: str = "搜索...",
        auto_search: bool = False,
        parent: Optional[QWidget] = None,
    ) -> None:
        """
        Initialize search bar.

        Args:
            placeholder: Placeholder text.
            auto_search: Enable real-time search on text change.
            parent: Parent widget.
        """
        super().__init__(parent)

        self.placeholder = placeholder
        self.auto_search = auto_search

        self._init_ui()

    def _init_ui(self) -> None:
        """Initialize UI components."""
        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        # Search input
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText(self.placeholder)
        self.search_input.setClearButtonEnabled(True)
        self.search_input.returnPressed.connect(self._on_search)

        if self.auto_search:
            self.search_input.textChanged.connect(self._on_text_changed)

        layout.addWidget(self.search_input)

        # Search button
        self.search_btn = QPushButton("搜索")
        self.search_btn.setObjectName("searchButton")
        self.search_btn.clicked.connect(self._on_search)
        layout.addWidget(self.search_btn)

        # Clear button
        self.clear_btn = QPushButton("清除")
        self.clear_btn.setObjectName("clearButton")
        self.clear_btn.clicked.connect(self._on_clear)
        layout.addWidget(self.clear_btn)

    def _on_search(self) -> None:
        """Handle search button click."""
        search_text = self.search_input.text().strip()
        self.searchTriggered.emit(search_text)

    def _on_text_changed(self, text: str) -> None:
        """Handle text change."""
        self.textChanged.emit(text)

        if self.auto_search:
            self.searchTriggered.emit(text.strip())

    def _on_clear(self) -> None:
        """Handle clear button click."""
        self.search_input.clear()
        self.cleared.emit()
        self.searchTriggered.emit("")

    def get_text(self) -> str:
        """
        Get current search text.

        Returns:
            Current text.
        """
        return self.search_input.text().strip()

    def set_text(self, text: str) -> None:
        """
        Set search text.

        Args:
            text: Text to set.
        """
        self.search_input.setText(text)

    def clear(self) -> None:
        """Clear search text."""
        self.search_input.clear()

    def set_enabled(self, enabled: bool) -> None:
        """
        Enable/disable search bar.

        Args:
            enabled: Enable state.
        """
        self.search_input.setEnabled(enabled)
        self.search_btn.setEnabled(enabled)
        self.clear_btn.setEnabled(enabled)
