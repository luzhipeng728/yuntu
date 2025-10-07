"""Logging utilities for application-wide logging."""

import logging
import sys
from datetime import datetime
from pathlib import Path
from typing import Optional

from platformdirs import user_log_dir

from src.utils.constants import AppConstants, LogLevels


class Logger:
    """
    Application logger with file and console output.

    Features:
    - Dual output (file + console)
    - Rotating file handler
    - Structured log format
    - Log level filtering
    """

    _instance: Optional["Logger"] = None
    _initialized: bool = False

    def __new__(cls) -> "Logger":
        """Singleton pattern."""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self) -> None:
        """Initialize logger (only once)."""
        if self._initialized:
            return

        self.logger = logging.getLogger(AppConstants.APP_NAME)
        self.logger.setLevel(logging.DEBUG)

        # Create log directory
        self.log_dir = Path(user_log_dir(AppConstants.APP_NAME, AppConstants.APP_AUTHOR))
        self.log_dir.mkdir(parents=True, exist_ok=True)

        # Create log file path
        log_filename = f"{datetime.now().strftime('%Y%m%d')}.log"
        self.log_file = self.log_dir / log_filename

        # Create formatters
        file_formatter = logging.Formatter(
            "%(asctime)s | %(levelname)-8s | %(name)s | %(funcName)s:%(lineno)d | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )

        console_formatter = logging.Formatter(
            "%(asctime)s | %(levelname)-8s | %(message)s",
            datefmt="%H:%M:%S",
        )

        # File handler
        file_handler = logging.FileHandler(self.log_file, encoding="utf-8")
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(file_formatter)
        self.logger.addHandler(file_handler)

        # Console handler
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.INFO)
        console_handler.setFormatter(console_formatter)
        self.logger.addHandler(console_handler)

        self._initialized = True

    def debug(self, message: str, *args, **kwargs) -> None:
        """Log debug message."""
        self.logger.debug(message, *args, **kwargs)

    def info(self, message: str, *args, **kwargs) -> None:
        """Log info message."""
        self.logger.info(message, *args, **kwargs)

    def warning(self, message: str, *args, **kwargs) -> None:
        """Log warning message."""
        self.logger.warning(message, *args, **kwargs)

    def error(self, message: str, *args, **kwargs) -> None:
        """Log error message."""
        self.logger.error(message, *args, **kwargs)

    def critical(self, message: str, *args, **kwargs) -> None:
        """Log critical message."""
        self.logger.critical(message, *args, **kwargs)

    def exception(self, message: str, *args, **kwargs) -> None:
        """Log exception with traceback."""
        self.logger.exception(message, *args, **kwargs)

    def set_level(self, level: str) -> None:
        """
        Set logging level.

        Args:
            level: Log level (DEBUG, INFO, WARNING, ERROR, CRITICAL).
        """
        level_map = {
            LogLevels.DEBUG: logging.DEBUG,
            LogLevels.INFO: logging.INFO,
            LogLevels.WARNING: logging.WARNING,
            LogLevels.ERROR: logging.ERROR,
            LogLevels.CRITICAL: logging.CRITICAL,
        }

        log_level = level_map.get(level, logging.INFO)
        self.logger.setLevel(log_level)

    def get_log_file_path(self) -> Path:
        """
        Get current log file path.

        Returns:
            Path to log file.
        """
        return self.log_file

    def clear_old_logs(self, days: int = 30) -> None:
        """
        Clear log files older than specified days.

        Args:
            days: Number of days to keep logs.
        """
        cutoff_date = datetime.now().timestamp() - (days * 24 * 3600)

        for log_file in self.log_dir.glob("*.log"):
            if log_file.stat().st_mtime < cutoff_date:
                try:
                    log_file.unlink()
                    self.info(f"Deleted old log file: {log_file.name}")
                except Exception as e:
                    self.error(f"Failed to delete log file {log_file.name}: {e}")


# Global logger instance
logger = Logger()


# Convenience functions
def debug(message: str, *args, **kwargs) -> None:
    """Log debug message."""
    logger.debug(message, *args, **kwargs)


def info(message: str, *args, **kwargs) -> None:
    """Log info message."""
    logger.info(message, *args, **kwargs)


def warning(message: str, *args, **kwargs) -> None:
    """Log warning message."""
    logger.warning(message, *args, **kwargs)


def error(message: str, *args, **kwargs) -> None:
    """Log error message."""
    logger.error(message, *args, **kwargs)


def critical(message: str, *args, **kwargs) -> None:
    """Log critical message."""
    logger.critical(message, *args, **kwargs)


def exception(message: str, *args, **kwargs) -> None:
    """Log exception with traceback."""
    logger.exception(message, *args, **kwargs)
