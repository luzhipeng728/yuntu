#!/usr/bin/env python3
"""Application entry point."""

import sys
from pathlib import Path

# Add src to path
src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))

from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import Qt

from router.router import Router
from router.routes import register_routes
from views.screens.main_window import MainWindow


def main() -> int:
    """Run the application."""
    # Enable high DPI scaling
    QApplication.setHighDpiScaleFactorRoundingPolicy(
        Qt.HighDpiScaleFactorRoundingPolicy.PassThrough
    )

    app = QApplication(sys.argv)
    app.setApplicationName("盛世云图渲染客户端")
    app.setOrganizationName("盛世云图")

    # Apply global stylesheet
    app.setStyleSheet("""
        * {
            font-family: "Microsoft YaHei", "PingFang SC", "Helvetica Neue", Arial, sans-serif;
        }
        QWidget {
            background-color: #1a1a1a;
            color: #e0e0e0;
        }
        QComboBox {
            background-color: #2a2a2a;
            border: 1px solid #3a3a3a;
            border-radius: 4px;
            padding: 5px 10px;
            color: #e0e0e0;
        }
        QComboBox::drop-down {
            border: none;
            width: 20px;
        }
        QComboBox::down-arrow {
            image: none;
            border-left: 4px solid transparent;
            border-right: 4px solid transparent;
            border-top: 6px solid #888;
            margin-right: 5px;
        }
        QComboBox QAbstractItemView {
            background-color: #2a2a2a;
            border: 1px solid #3a3a3a;
            selection-background-color: #00d4aa;
            color: #e0e0e0;
        }
        QLineEdit {
            background-color: #2a2a2a;
            border: 1px solid #3a3a3a;
            border-radius: 4px;
            padding: 5px 10px;
            color: #e0e0e0;
        }
        QLineEdit:focus {
            border-color: #00d4aa;
        }
        QPushButton {
            background-color: #2a2a2a;
            border: 1px solid #3a3a3a;
            border-radius: 4px;
            padding: 6px 15px;
            color: #e0e0e0;
        }
        QPushButton:hover {
            background-color: #3a3a3a;
            border-color: #4a4a4a;
        }
        QPushButton:pressed {
            background-color: #1a1a1a;
        }
        QPushButton#firstChargeButton {
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 #ff6b6b, stop:1 #ff8e53);
            border: none;
            color: white;
            font-weight: bold;
        }
        QPushButton#firstChargeButton:hover {
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 #ff5252, stop:1 #ff7a3a);
        }
        QPushButton#serviceButton {
            border: 1px solid #00d4aa;
            color: #00d4aa;
        }
        QPushButton#serviceButton:hover {
            background-color: rgba(0, 212, 170, 0.1);
        }
        QWidget#userProfile {
            background-color: #2a2a2a;
            border-radius: 20px;
        }
        QWidget#userProfile:hover {
            background-color: #3a3a3a;
        }
        QLabel#userAvatar {
            background-color: #00d4aa;
            color: white;
            border-radius: 16px;
            font-weight: bold;
        }
        QLabel#userName {
            color: #e0e0e0;
            font-weight: 500;
        }
        QScrollBar:vertical {
            background-color: #1a1a1a;
            width: 12px;
            border: none;
        }
        QScrollBar::handle:vertical {
            background-color: #3a3a3a;
            border-radius: 6px;
            min-height: 30px;
        }
        QScrollBar::handle:vertical:hover {
            background-color: #4a4a4a;
        }
        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
            height: 0px;
        }
        QScrollBar:horizontal {
            background-color: #1a1a1a;
            height: 12px;
            border: none;
        }
        QScrollBar::handle:horizontal {
            background-color: #3a3a3a;
            border-radius: 6px;
            min-width: 30px;
        }
        QScrollBar::handle:horizontal:hover {
            background-color: #4a4a4a;
        }
        QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
            width: 0px;
        }
    """)

    # Create router and register routes
    router = Router()
    register_routes(router)

    # Create main window
    main_window = MainWindow(router)
    main_window.setWindowTitle("盛世云图 - 云渲染客户端")
    main_window.resize(1400, 900)

    # Initialize router with main window
    router.main_window = main_window

    # Navigate to initial route (render jobs)
    router.navigate("/jobs")

    main_window.show()

    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
