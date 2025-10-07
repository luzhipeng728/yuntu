"""Formatting utilities for display and conversion."""

from datetime import datetime, timedelta
from decimal import Decimal
from pathlib import Path
from typing import Optional, Union


class Formatters:
    """Collection of formatting utilities."""

    @staticmethod
    def format_file_size(size_bytes: int) -> str:
        """
        Format file size in human-readable format.

        Args:
            size_bytes: Size in bytes.

        Returns:
            Formatted size string (e.g., "1.5 GB").
        """
        units = ["B", "KB", "MB", "GB", "TB"]
        size = float(size_bytes)
        unit_index = 0

        while size >= 1024 and unit_index < len(units) - 1:
            size /= 1024
            unit_index += 1

        if unit_index == 0:
            return f"{int(size)} {units[unit_index]}"
        else:
            return f"{size:.2f} {units[unit_index]}"

    @staticmethod
    def format_duration(seconds: Union[int, float, timedelta]) -> str:
        """
        Format duration in human-readable format.

        Args:
            seconds: Duration in seconds or timedelta object.

        Returns:
            Formatted duration string (e.g., "2h 30m 15s").
        """
        if isinstance(seconds, timedelta):
            total_seconds = int(seconds.total_seconds())
        else:
            total_seconds = int(seconds)

        if total_seconds < 0:
            return "0s"

        hours = total_seconds // 3600
        minutes = (total_seconds % 3600) // 60
        secs = total_seconds % 60

        parts = []
        if hours > 0:
            parts.append(f"{hours}h")
        if minutes > 0:
            parts.append(f"{minutes}m")
        if secs > 0 or not parts:
            parts.append(f"{secs}s")

        return " ".join(parts)

    @staticmethod
    def format_price(amount: Decimal, currency: str = "¥") -> str:
        """
        Format price with currency symbol.

        Args:
            amount: Price amount.
            currency: Currency symbol.

        Returns:
            Formatted price string (e.g., "¥99.99").
        """
        return f"{currency}{amount:.2f}"

    @staticmethod
    def format_datetime(dt: datetime, format_type: str = "full") -> str:
        """
        Format datetime in various formats.

        Args:
            dt: Datetime object.
            format_type: Format type ("full", "date", "time", "relative").

        Returns:
            Formatted datetime string.
        """
        if format_type == "full":
            return dt.strftime("%Y-%m-%d %H:%M:%S")
        elif format_type == "date":
            return dt.strftime("%Y-%m-%d")
        elif format_type == "time":
            return dt.strftime("%H:%M:%S")
        elif format_type == "relative":
            return Formatters.format_relative_time(dt)
        else:
            return dt.isoformat()

    @staticmethod
    def format_relative_time(dt: datetime) -> str:
        """
        Format datetime as relative time (e.g., "2 hours ago").

        Args:
            dt: Datetime object.

        Returns:
            Relative time string.
        """
        now = datetime.now()
        diff = now - dt

        if diff.total_seconds() < 60:
            return "刚刚"
        elif diff.total_seconds() < 3600:
            minutes = int(diff.total_seconds() / 60)
            return f"{minutes}分钟前"
        elif diff.total_seconds() < 86400:
            hours = int(diff.total_seconds() / 3600)
            return f"{hours}小时前"
        elif diff.days < 7:
            return f"{diff.days}天前"
        elif diff.days < 30:
            weeks = diff.days // 7
            return f"{weeks}周前"
        elif diff.days < 365:
            months = diff.days // 30
            return f"{months}个月前"
        else:
            years = diff.days // 365
            return f"{years}年前"

    @staticmethod
    def format_percentage(value: float, decimals: int = 0) -> str:
        """
        Format percentage.

        Args:
            value: Percentage value (0-100).
            decimals: Number of decimal places.

        Returns:
            Formatted percentage string (e.g., "75%").
        """
        return f"{value:.{decimals}f}%"

    @staticmethod
    def format_frame_range(start: int, end: int, step: int = 1) -> str:
        """
        Format frame range.

        Args:
            start: Start frame.
            end: End frame.
            step: Frame step.

        Returns:
            Formatted frame range string (e.g., "1-100x1").
        """
        if step == 1:
            return f"{start}-{end}"
        else:
            return f"{start}-{end}x{step}"

    @staticmethod
    def format_resolution(width: int, height: int) -> str:
        """
        Format resolution.

        Args:
            width: Width in pixels.
            height: Height in pixels.

        Returns:
            Formatted resolution string (e.g., "1920x1080").
        """
        return f"{width}x{height}"

    @staticmethod
    def format_phone(phone: str) -> str:
        """
        Format phone number with spaces.

        Args:
            phone: Phone number.

        Returns:
            Formatted phone string (e.g., "138 0013 8000").
        """
        if len(phone) == 11:
            return f"{phone[:3]} {phone[3:7]} {phone[7:]}"
        return phone

    @staticmethod
    def format_file_path(file_path: Path, max_length: int = 50) -> str:
        """
        Format file path with ellipsis if too long.

        Args:
            file_path: File path.
            max_length: Maximum length.

        Returns:
            Formatted path string.
        """
        path_str = str(file_path)
        if len(path_str) <= max_length:
            return path_str

        # Show start and end of path
        start_len = max_length // 2 - 2
        end_len = max_length - start_len - 3

        return f"{path_str[:start_len]}...{path_str[-end_len:]}"

    @staticmethod
    def format_speed(bytes_per_second: float) -> str:
        """
        Format transfer speed.

        Args:
            bytes_per_second: Speed in bytes per second.

        Returns:
            Formatted speed string (e.g., "5.2 MB/s").
        """
        return f"{Formatters.format_file_size(int(bytes_per_second))}/s"

    @staticmethod
    def truncate_text(text: str, max_length: int, suffix: str = "...") -> str:
        """
        Truncate text with suffix.

        Args:
            text: Text to truncate.
            max_length: Maximum length.
            suffix: Suffix to add when truncated.

        Returns:
            Truncated text.
        """
        if len(text) <= max_length:
            return text

        return text[: max_length - len(suffix)] + suffix

    @staticmethod
    def format_number(number: Union[int, float], separator: str = ",") -> str:
        """
        Format number with thousands separator.

        Args:
            number: Number to format.
            separator: Thousands separator.

        Returns:
            Formatted number string (e.g., "1,234,567").
        """
        return f"{number:,}".replace(",", separator)
