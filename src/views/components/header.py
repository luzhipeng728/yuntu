"""Header component for page titles and actions."""

from typing import List, Optional

from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import QHBoxLayout, QLabel, QPushButton, QWidget


class Header(QWidget):
    """
    Reusable header component.

    Features:
    - Page title and breadcrumb
    - Action buttons
    - Back navigation
    """

    # Signals
    backClicked = pyqtSignal()
    actionClicked = pyqtSignal(str)  # action_id

    def __init__(
        self,
        title: str = "",
        show_back: bool = False,
        actions: Optional[List[dict]] = None,
        parent: Optional[QWidget] = None,
    ) -> None:
        """
        Initialize header.

        Args:
            title: Page title.
            show_back: Show back button.
            actions: Action buttons (list of dicts with 'id', 'text', 'icon').
            parent: Parent widget.
        """
        super().__init__(parent)

        self.title_text = title
        self.show_back = show_back
        self.actions_data = actions or []

        self.setObjectName("header")
        self.setFixedHeight(60)

        self._init_ui()

    def _init_ui(self) -> None:
        """Initialize UI components."""
        layout = QHBoxLayout(self)

        # Back button
        if self.show_back:
            self.back_btn = QPushButton("← 返回")
            self.back_btn.setObjectName("backButton")
            self.back_btn.clicked.connect(self.backClicked.emit)
            layout.addWidget(self.back_btn)

        # Title
        self.title_label = QLabel(self.title_text)
        self.title_label.setObjectName("headerTitle")
        layout.addWidget(self.title_label)

        layout.addStretch()

        # Action buttons
        for action in self.actions_data:
            btn = QPushButton(f"{action.get('icon', '')} {action['text']}")
            btn.setObjectName("actionButton")
            btn.clicked.connect(lambda checked, aid=action["id"]: self.actionClicked.emit(aid))
            layout.addWidget(btn)

    def set_title(self, title: str) -> None:
        """
        Set header title.

        Args:
            title: Title text.
        """
        self.title_label.setText(title)

    def add_action(self, action_id: str, text: str, icon: str = "") -> QPushButton:
        """
        Add action button.

        Args:
            action_id: Action ID.
            text: Button text.
            icon: Icon text or emoji.

        Returns:
            Created button.
        """
        btn = QPushButton(f"{icon} {text}" if icon else text)
        btn.setObjectName("actionButton")
        btn.clicked.connect(lambda: self.actionClicked.emit(action_id))
        self.layout().addWidget(btn)
        return btn
