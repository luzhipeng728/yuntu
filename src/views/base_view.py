"""Base view class providing common functionality for all UI views."""

from typing import Optional

from PyQt6.QtCore import pyqtSignal
from PyQt6.QtWidgets import QWidget


class BaseView(QWidget):
    """
    Abstract base class for all views.

    Provides:
    - Lifecycle signals
    - Template methods for view lifecycle
    - Common styling support
    - Loading state management
    """

    # Lifecycle signals
    initialized = pyqtSignal()
    shown = pyqtSignal()
    hidden = pyqtSignal()
    destroyed = pyqtSignal()

    def __init__(self, parent: Optional[QWidget] = None) -> None:
        """
        Initialize the base view.

        Args:
            parent: Optional parent widget.
        """
        super().__init__(parent)
        self._is_loading = False
        self.on_init()
        self.initialized.emit()

    def on_init(self) -> None:
        """
        Template method called during initialization.

        Override this method to perform custom initialization logic.
        """
        pass

    def on_show(self) -> None:
        """
        Template method called when the view is shown.

        Override this method to perform actions when view becomes visible.
        """
        pass

    def on_hide(self) -> None:
        """
        Template method called when the view is hidden.

        Override this method to perform cleanup when view is hidden.
        """
        pass

    def showEvent(self, event) -> None:  # type: ignore
        """Handle show event."""
        super().showEvent(event)
        self.on_show()
        self.shown.emit()

    def hideEvent(self, event) -> None:  # type: ignore
        """Handle hide event."""
        super().hideEvent(event)
        self.on_hide()
        self.hidden.emit()

    def closeEvent(self, event) -> None:  # type: ignore
        """Handle close event."""
        super().closeEvent(event)
        self.destroyed.emit()

    def set_loading(self, is_loading: bool) -> None:
        """
        Set loading state for the view.

        Args:
            is_loading: True to show loading state, False to hide.
        """
        self._is_loading = is_loading
        self.setEnabled(not is_loading)
        # Subclasses can override to show loading spinner, etc.

    def is_loading(self) -> bool:
        """
        Check if view is in loading state.

        Returns:
            True if loading, False otherwise.
        """
        return self._is_loading

    def apply_styles(self, stylesheet: str) -> None:
        """
        Apply custom stylesheet to the view.

        Args:
            stylesheet: QSS stylesheet string.
        """
        self.setStyleSheet(stylesheet)
