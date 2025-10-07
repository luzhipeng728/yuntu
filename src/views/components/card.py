"""Card component for content grouping."""

from typing import Optional

from PyQt6.QtWidgets import QFrame, QHBoxLayout, QLabel, QPushButton, QVBoxLayout, QWidget


class Card(QFrame):
    """
    Reusable card component.

    Features:
    - Title and subtitle
    - Content area
    - Action buttons
    - Collapsible (optional)
    """

    def __init__(
        self,
        title: str = "",
        subtitle: str = "",
        collapsible: bool = False,
        parent: Optional[QWidget] = None,
    ) -> None:
        """
        Initialize card.

        Args:
            title: Card title.
            subtitle: Card subtitle.
            collapsible: Enable collapse/expand.
            parent: Parent widget.
        """
        super().__init__(parent)

        self.title_text = title
        self.subtitle_text = subtitle
        self.collapsible = collapsible
        self.collapsed = False

        self.setObjectName("card")
        self.setFrameStyle(QFrame.Shape.StyledPanel | QFrame.Shadow.Raised)

        self._init_ui()

    def _init_ui(self) -> None:
        """Initialize UI components."""
        main_layout = QVBoxLayout(self)

        # Header
        header_layout = QHBoxLayout()

        # Title section
        title_layout = QVBoxLayout()

        if self.title_text:
            self.title_label = QLabel(self.title_text)
            self.title_label.setObjectName("cardTitle")
            title_layout.addWidget(self.title_label)

        if self.subtitle_text:
            self.subtitle_label = QLabel(self.subtitle_text)
            self.subtitle_label.setObjectName("cardSubtitle")
            title_layout.addWidget(self.subtitle_label)

        header_layout.addLayout(title_layout)
        header_layout.addStretch()

        # Collapse button
        if self.collapsible:
            self.collapse_btn = QPushButton("▼")
            self.collapse_btn.setObjectName("collapseButton")
            self.collapse_btn.setFixedSize(24, 24)
            self.collapse_btn.clicked.connect(self._toggle_collapse)
            header_layout.addWidget(self.collapse_btn)

        main_layout.addLayout(header_layout)

        # Content area
        self.content_widget = QWidget()
        self.content_layout = QVBoxLayout(self.content_widget)
        self.content_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.addWidget(self.content_widget)

    def set_content(self, widget: QWidget) -> None:
        """
        Set card content.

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
        Add widget to card content.

        Args:
            widget: Widget to add.
        """
        self.content_layout.addWidget(widget)

    def set_title(self, title: str) -> None:
        """
        Set card title.

        Args:
            title: Title text.
        """
        if hasattr(self, "title_label"):
            self.title_label.setText(title)

    def set_subtitle(self, subtitle: str) -> None:
        """
        Set card subtitle.

        Args:
            subtitle: Subtitle text.
        """
        if hasattr(self, "subtitle_label"):
            self.subtitle_label.setText(subtitle)

    def _toggle_collapse(self) -> None:
        """Toggle card collapse state."""
        if self.collapsed:
            self.content_widget.setVisible(True)
            self.collapse_btn.setText("▼")
            self.collapsed = False
        else:
            self.content_widget.setVisible(False)
            self.collapse_btn.setText("▶")
            self.collapsed = True

    def set_collapsed(self, collapsed: bool) -> None:
        """
        Set collapse state.

        Args:
            collapsed: Collapse state.
        """
        if collapsed != self.collapsed:
            self._toggle_collapse()
