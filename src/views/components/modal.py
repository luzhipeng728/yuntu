"""Modal dialog component for overlays."""

from typing import Optional

from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import (
    QDialog,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class Modal(QDialog):
    """
    Reusable modal dialog component.

    Features:
    - Custom title and content
    - Confirm/cancel actions
    - Custom button configuration
    - Close on backdrop click
    """

    # Signals
    confirmed = pyqtSignal()
    cancelled = pyqtSignal()

    def __init__(
        self,
        title: str = "",
        width: int = 500,
        height: int = 300,
        show_buttons: bool = True,
        parent: Optional[QWidget] = None,
    ) -> None:
        """
        Initialize modal.

        Args:
            title: Modal title.
            width: Modal width.
            height: Modal height.
            show_buttons: Show confirm/cancel buttons.
            parent: Parent widget.
        """
        super().__init__(parent)

        self.title_text = title
        self.show_buttons = show_buttons

        self.setObjectName("modal")
        self.setFixedSize(width, height)
        self.setModal(True)
        self.setWindowFlags(Qt.WindowType.Dialog | Qt.WindowType.FramelessWindowHint)

        self._init_ui()

    def _init_ui(self) -> None:
        """Initialize UI components."""
        main_layout = QVBoxLayout(self)

        # Title bar
        title_bar = QWidget()
        title_bar.setObjectName("modalTitleBar")
        title_layout = QHBoxLayout(title_bar)

        self.title_label = QLabel(self.title_text)
        self.title_label.setObjectName("modalTitle")
        title_layout.addWidget(self.title_label)

        title_layout.addStretch()

        # Close button
        close_btn = QPushButton("×")
        close_btn.setObjectName("modalCloseButton")
        close_btn.setFixedSize(24, 24)
        close_btn.clicked.connect(self.reject)
        title_layout.addWidget(close_btn)

        main_layout.addWidget(title_bar)

        # Content area
        self.content_widget = QWidget()
        self.content_layout = QVBoxLayout(self.content_widget)
        main_layout.addWidget(self.content_widget, 1)

        # Button bar
        if self.show_buttons:
            button_bar = QWidget()
            button_layout = QHBoxLayout(button_bar)
            button_layout.addStretch()

            self.cancel_btn = QPushButton("取消")
            self.cancel_btn.setObjectName("cancelButton")
            self.cancel_btn.clicked.connect(self._on_cancel)
            button_layout.addWidget(self.cancel_btn)

            self.confirm_btn = QPushButton("确认")
            self.confirm_btn.setObjectName("confirmButton")
            self.confirm_btn.clicked.connect(self._on_confirm)
            button_layout.addWidget(self.confirm_btn)

            main_layout.addWidget(button_bar)

    def set_content(self, widget: QWidget) -> None:
        """
        Set modal content.

        Args:
            widget: Content widget.
        """
        # Clear existing content
        while self.content_layout.count():
            item = self.content_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        # Add new content
        self.content_layout.addWidget(widget)

    def add_content(self, widget: QWidget) -> None:
        """
        Add widget to modal content.

        Args:
            widget: Widget to add.
        """
        self.content_layout.addWidget(widget)

    def set_title(self, title: str) -> None:
        """
        Set modal title.

        Args:
            title: Title text.
        """
        self.title_label.setText(title)

    def set_confirm_text(self, text: str) -> None:
        """
        Set confirm button text.

        Args:
            text: Button text.
        """
        if hasattr(self, "confirm_btn"):
            self.confirm_btn.setText(text)

    def set_cancel_text(self, text: str) -> None:
        """
        Set cancel button text.

        Args:
            text: Button text.
        """
        if hasattr(self, "cancel_btn"):
            self.cancel_btn.setText(text)

    def _on_confirm(self) -> None:
        """Handle confirm button click."""
        self.confirmed.emit()
        self.accept()

    def _on_cancel(self) -> None:
        """Handle cancel button click."""
        self.cancelled.emit()
        self.reject()

    @staticmethod
    def show_confirm(
        title: str,
        message: str,
        parent: Optional[QWidget] = None,
    ) -> bool:
        """
        Show confirmation dialog.

        Args:
            title: Dialog title.
            message: Confirmation message.
            parent: Parent widget.

        Returns:
            True if confirmed, False if cancelled.
        """
        modal = Modal(title=title, height=200, parent=parent)

        message_label = QLabel(message)
        message_label.setWordWrap(True)
        message_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        modal.set_content(message_label)

        return modal.exec() == QDialog.DialogCode.Accepted

    @staticmethod
    def show_alert(
        title: str,
        message: str,
        parent: Optional[QWidget] = None,
    ) -> None:
        """
        Show alert dialog.

        Args:
            title: Dialog title.
            message: Alert message.
            parent: Parent widget.
        """
        modal = Modal(title=title, height=200, show_buttons=False, parent=parent)

        content_widget = QWidget()
        layout = QVBoxLayout(content_widget)

        message_label = QLabel(message)
        message_label.setWordWrap(True)
        message_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(message_label)

        ok_btn = QPushButton("确定")
        ok_btn.clicked.connect(modal.accept)
        layout.addWidget(ok_btn)

        modal.set_content(content_widget)
        modal.exec()
