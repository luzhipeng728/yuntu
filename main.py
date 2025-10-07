"""Main application entry point."""

import sys
from pathlib import Path

from PyQt6.QtWidgets import QApplication

from src.router.router import Router
from src.router.routes import LOGIN_ROUTE, register_routes
from src.utils.logger import logger
from src.views.screens.login_screen import LoginScreen
from src.views.screens.main_window import MainWindow


class Application:
    """Main application class."""

    def __init__(self) -> None:
        """Initialize application."""
        # Create Qt application
        self.app = QApplication(sys.argv)
        self.app.setApplicationName("盛世云图渲染客户端")

        # Setup logger
        logger.info("Application starting...")

        # Load stylesheet
        self._load_stylesheet()

        # Create router
        self.router = Router()

        # Register routes
        self._register_routes()

        # Show login screen
        self.show_login()

    def _load_stylesheet(self) -> None:
        """Load application stylesheet."""
        style_files = [
            Path("resources/styles/main.qss"),
            Path("resources/styles/components.qss"),
        ]

        combined_styles = ""
        for style_file in style_files:
            if style_file.exists():
                with open(style_file, "r", encoding="utf-8") as f:
                    combined_styles += f.read() + "\n"

        if combined_styles:
            self.app.setStyleSheet(combined_styles)
            logger.info("Stylesheets loaded successfully")
        else:
            logger.warning("No stylesheets found")

    def _register_routes(self) -> None:
        """Register application routes."""
        # Register login screen
        self.router.register(LOGIN_ROUTE, LoginScreen)

        # Register other routes
        register_routes(self.router)

        logger.info("Routes registered")

    def show_login(self) -> None:
        """Show login screen."""
        from PyQt6.QtCore import Qt

        login_screen = LoginScreen()
        login_screen.setWindowTitle("登录 - 盛世云图")
        login_screen.resize(800, 500)
        login_screen.setWindowFlags(login_screen.windowFlags() | Qt.WindowType.WindowStaysOnTopHint)
        login_screen.show()
        login_screen.raise_()
        login_screen.activateWindow()

        self.router.navigate(LOGIN_ROUTE)

        logger.info("Login screen displayed")

    def show_main_window(self) -> None:
        """Show main application window."""
        from src.utils.constants import NavigationPaths

        main_window = MainWindow(router=self.router)
        main_window.setWindowTitle("盛世云图渲染客户端")
        main_window.resize(1280, 800)
        main_window.show()

        self.router.main_window = main_window

        # Navigate to default route (render jobs)
        self.router.navigate(NavigationPaths.RENDER_JOBS)

        logger.info("Main window displayed")

    def run(self) -> int:
        """
        Run application event loop.

        Returns:
            Exit code.
        """
        logger.info("Application running")
        return self.app.exec()


def main() -> None:
    """Main entry point."""
    app = Application()
    exit_code = app.run()

    logger.info(f"Application exiting with code {exit_code}")
    sys.exit(exit_code)


if __name__ == "__main__":
    main()
