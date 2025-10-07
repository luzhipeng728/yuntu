"""Test UI without login - directly show main window."""

import sys
from pathlib import Path

from PyQt6.QtWidgets import QApplication

from src.router.router import Router
from src.router.routes import register_routes
from src.utils.constants import NavigationPaths
from src.utils.logger import logger
from src.views.screens.main_window import MainWindow


def load_stylesheet(app: QApplication) -> None:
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
        app.setStyleSheet(combined_styles)
        logger.info("Stylesheets loaded successfully")


def main() -> None:
    """Test UI entry point."""
    app = QApplication(sys.argv)
    app.setApplicationName("盛世云图渲染客户端")

    logger.info("Test UI starting...")

    # Load stylesheet
    load_stylesheet(app)

    # Create router
    router = Router()

    # Register routes
    register_routes(router)

    # Create and show main window
    from PyQt6.QtCore import Qt

    main_window = MainWindow(router=router)
    main_window.setWindowTitle("盛世云图渲染客户端 - 测试")
    main_window.resize(1280, 800)
    main_window.setWindowFlags(main_window.windowFlags() | Qt.WindowType.WindowStaysOnTopHint)
    main_window.show()
    main_window.raise_()
    main_window.activateWindow()

    router.main_window = main_window

    # Set mock user profile
    main_window.set_user_profile("Daniu6688")

    # Navigate to render jobs by default
    router.navigate(NavigationPaths.RENDER_JOBS)

    logger.info("Test UI displayed")

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
