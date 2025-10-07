"""Base controller class providing common functionality for all controllers."""

from typing import TYPE_CHECKING, Any, Optional

from PyQt6.QtWidgets import QMessageBox

if TYPE_CHECKING:
    from src.router.router import Router


class BaseController:
    """
    Abstract base class for all controllers.

    Provides:
    - Navigation support via Router
    - Common user feedback methods (error/success messages)
    - Resource cleanup
    """

    def __init__(self, router: Optional["Router"] = None) -> None:
        """
        Initialize the base controller.

        Args:
            router: Optional Router instance for navigation.
        """
        self.router = router

    def navigate(self, path: str, **kwargs: Any) -> None:
        """
        Navigate to a different route.

        Args:
            path: Route path to navigate to.
            **kwargs: Additional arguments to pass to the view.

        Raises:
            ValueError: If router is not set.
        """
        if self.router is None:
            raise ValueError("Router not set on controller")
        self.router.navigate(path, **kwargs)

    def show_error(self, message: str, title: str = "错误") -> None:
        """
        Show an error message to the user.

        Args:
            message: Error message to display.
            title: Dialog title (default: "错误").
        """
        msg_box = QMessageBox()
        msg_box.setIcon(QMessageBox.Icon.Critical)
        msg_box.setWindowTitle(title)
        msg_box.setText(message)
        msg_box.setStandardButtons(QMessageBox.StandardButton.Ok)
        msg_box.exec()

    def show_success(self, message: str, title: str = "成功") -> None:
        """
        Show a success message to the user.

        Args:
            message: Success message to display.
            title: Dialog title (default: "成功").
        """
        msg_box = QMessageBox()
        msg_box.setIcon(QMessageBox.Icon.Information)
        msg_box.setWindowTitle(title)
        msg_box.setText(message)
        msg_box.setStandardButtons(QMessageBox.StandardButton.Ok)
        msg_box.exec()

    def show_warning(self, message: str, title: str = "警告") -> None:
        """
        Show a warning message to the user.

        Args:
            message: Warning message to display.
            title: Dialog title (default: "警告").
        """
        msg_box = QMessageBox()
        msg_box.setIcon(QMessageBox.Icon.Warning)
        msg_box.setWindowTitle(title)
        msg_box.setText(message)
        msg_box.setStandardButtons(QMessageBox.StandardButton.Ok)
        msg_box.exec()

    def confirm(self, message: str, title: str = "确认") -> bool:
        """
        Show a confirmation dialog.

        Args:
            message: Confirmation message to display.
            title: Dialog title (default: "确认").

        Returns:
            True if user confirmed, False otherwise.
        """
        msg_box = QMessageBox()
        msg_box.setIcon(QMessageBox.Icon.Question)
        msg_box.setWindowTitle(title)
        msg_box.setText(message)
        msg_box.setStandardButtons(
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        result = msg_box.exec()
        return result == QMessageBox.StandardButton.Yes

    def cleanup(self) -> None:
        """
        Clean up resources used by the controller.

        Override this method to perform custom cleanup logic.
        """
        pass
