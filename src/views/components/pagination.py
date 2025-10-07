"""Pagination component for data tables."""

from typing import Optional

from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import QHBoxLayout, QLabel, QPushButton, QSpinBox, QWidget


class Pagination(QWidget):
    """
    Reusable pagination component.

    Features:
    - Page navigation
    - Page size selection
    - Total count display
    - Jump to page
    """

    # Signals
    pageChanged = pyqtSignal(int)  # page_number
    pageSizeChanged = pyqtSignal(int)  # page_size

    def __init__(
        self,
        total: int = 0,
        page: int = 1,
        page_size: int = 20,
        page_sizes: Optional[list] = None,
        parent: Optional[QWidget] = None,
    ) -> None:
        """
        Initialize pagination.

        Args:
            total: Total items count.
            page: Current page (1-indexed).
            page_size: Items per page.
            page_sizes: Available page size options.
            parent: Parent widget.
        """
        super().__init__(parent)

        self.total = total
        self.current_page = page
        self.page_size = page_size
        self.page_sizes = page_sizes or [10, 20, 50, 100]

        self.setObjectName("pagination")
        self._init_ui()
        self._update_ui()

    def _init_ui(self) -> None:
        """Initialize UI components."""
        layout = QHBoxLayout(self)

        # Total count
        self.total_label = QLabel()
        self.total_label.setObjectName("totalLabel")
        layout.addWidget(self.total_label)

        layout.addStretch()

        # First page
        self.first_btn = QPushButton("首页")
        self.first_btn.clicked.connect(lambda: self._go_to_page(1))
        layout.addWidget(self.first_btn)

        # Previous page
        self.prev_btn = QPushButton("上一页")
        self.prev_btn.clicked.connect(self._go_to_prev)
        layout.addWidget(self.prev_btn)

        # Page indicator
        self.page_label = QLabel()
        self.page_label.setObjectName("pageLabel")
        layout.addWidget(self.page_label)

        # Next page
        self.next_btn = QPushButton("下一页")
        self.next_btn.clicked.connect(self._go_to_next)
        layout.addWidget(self.next_btn)

        # Last page
        self.last_btn = QPushButton("末页")
        self.last_btn.clicked.connect(lambda: self._go_to_page(self._get_total_pages()))
        layout.addWidget(self.last_btn)

        # Jump to page
        layout.addWidget(QLabel("跳转"))
        self.jump_input = QSpinBox()
        self.jump_input.setMinimum(1)
        self.jump_input.setValue(1)
        self.jump_input.setFixedWidth(60)
        self.jump_input.valueChanged.connect(self._on_jump)
        layout.addWidget(self.jump_input)

        # Page size selector
        layout.addWidget(QLabel("每页"))
        self.size_input = QSpinBox()
        self.size_input.setMinimum(1)
        self.size_input.setMaximum(1000)
        self.size_input.setValue(self.page_size)
        self.size_input.setFixedWidth(60)
        self.size_input.valueChanged.connect(self._on_size_changed)
        layout.addWidget(self.size_input)
        layout.addWidget(QLabel("条"))

    def set_total(self, total: int) -> None:
        """
        Set total items count.

        Args:
            total: Total items.
        """
        self.total = total
        self._update_ui()

    def set_page(self, page: int) -> None:
        """
        Set current page.

        Args:
            page: Page number (1-indexed).
        """
        total_pages = self._get_total_pages()
        self.current_page = max(1, min(page, total_pages))
        self._update_ui()

    def set_page_size(self, page_size: int) -> None:
        """
        Set page size.

        Args:
            page_size: Items per page.
        """
        self.page_size = page_size
        self.size_input.setValue(page_size)
        self._update_ui()

    def _get_total_pages(self) -> int:
        """Get total pages count."""
        if self.total == 0 or self.page_size == 0:
            return 1
        return (self.total + self.page_size - 1) // self.page_size

    def _update_ui(self) -> None:
        """Update UI state."""
        total_pages = self._get_total_pages()

        # Update labels
        self.total_label.setText(f"共 {self.total} 条")
        self.page_label.setText(f"{self.current_page} / {total_pages}")

        # Update buttons
        self.first_btn.setEnabled(self.current_page > 1)
        self.prev_btn.setEnabled(self.current_page > 1)
        self.next_btn.setEnabled(self.current_page < total_pages)
        self.last_btn.setEnabled(self.current_page < total_pages)

        # Update jump input
        self.jump_input.setMaximum(max(1, total_pages))
        self.jump_input.setValue(self.current_page)

    def _go_to_page(self, page: int) -> None:
        """Navigate to specific page."""
        if page != self.current_page:
            self.current_page = page
            self._update_ui()
            self.pageChanged.emit(page)

    def _go_to_prev(self) -> None:
        """Navigate to previous page."""
        if self.current_page > 1:
            self._go_to_page(self.current_page - 1)

    def _go_to_next(self) -> None:
        """Navigate to next page."""
        total_pages = self._get_total_pages()
        if self.current_page < total_pages:
            self._go_to_page(self.current_page + 1)

    def _on_jump(self, page: int) -> None:
        """Handle jump to page."""
        self._go_to_page(page)

    def _on_size_changed(self, size: int) -> None:
        """Handle page size change."""
        if size != self.page_size:
            self.page_size = size
            self.current_page = 1  # Reset to first page
            self._update_ui()
            self.pageSizeChanged.emit(size)
            self.pageChanged.emit(1)
