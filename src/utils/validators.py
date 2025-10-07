"""Validation utilities for data validation."""

import re
from decimal import Decimal
from pathlib import Path
from typing import Optional


class Validators:
    """Collection of validation utilities."""

    @staticmethod
    def validate_phone(phone: str) -> bool:
        """
        Validate Chinese mobile phone number.

        Args:
            phone: Phone number to validate.

        Returns:
            True if valid, False otherwise.
        """
        pattern = r"^1[3-9]\d{9}$"
        return bool(re.match(pattern, phone))

    @staticmethod
    def validate_email(email: str) -> bool:
        """
        Validate email address.

        Args:
            email: Email to validate.

        Returns:
            True if valid, False otherwise.
        """
        pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
        return bool(re.match(pattern, email))

    @staticmethod
    def validate_ip_address(ip: str) -> bool:
        """
        Validate IP address (IPv4 or IPv6).

        Args:
            ip: IP address to validate.

        Returns:
            True if valid, False otherwise.
        """
        # IPv4 pattern
        ipv4_pattern = r"^(\d{1,3}\.){3}\d{1,3}$"
        if re.match(ipv4_pattern, ip):
            parts = ip.split(".")
            return all(0 <= int(part) <= 255 for part in parts)

        # IPv6 pattern (basic)
        ipv6_pattern = r"^[0-9a-fA-F:]+$"
        return bool(re.match(ipv6_pattern, ip))

    @staticmethod
    def validate_nickname(nickname: str) -> tuple[bool, Optional[str]]:
        """
        Validate nickname.

        Args:
            nickname: Nickname to validate.

        Returns:
            Tuple of (is_valid, error_message).
        """
        if not nickname:
            return False, "昵称不能为空"

        if len(nickname) < 1 or len(nickname) > 20:
            return False, "昵称长度必须在1-20个字符之间"

        # Check for invalid characters
        if re.search(r"[<>\"'/\\]", nickname):
            return False, "昵称包含非法字符"

        return True, None

    @staticmethod
    def validate_file_path(file_path: Path) -> tuple[bool, Optional[str]]:
        """
        Validate file path exists and is accessible.

        Args:
            file_path: File path to validate.

        Returns:
            Tuple of (is_valid, error_message).
        """
        if not file_path.exists():
            return False, f"文件不存在: {file_path}"

        if not file_path.is_file():
            return False, f"路径不是文件: {file_path}"

        if not file_path.stat().st_size > 0:
            return False, f"文件为空: {file_path}"

        return True, None

    @staticmethod
    def validate_directory_path(dir_path: Path) -> tuple[bool, Optional[str]]:
        """
        Validate directory path exists and is accessible.

        Args:
            dir_path: Directory path to validate.

        Returns:
            Tuple of (is_valid, error_message).
        """
        if not dir_path.exists():
            return False, f"目录不存在: {dir_path}"

        if not dir_path.is_dir():
            return False, f"路径不是目录: {dir_path}"

        return True, None

    @staticmethod
    def validate_price(amount: Decimal, min_amount: Decimal = Decimal("0")) -> tuple[bool, Optional[str]]:
        """
        Validate price/amount.

        Args:
            amount: Amount to validate.
            min_amount: Minimum allowed amount.

        Returns:
            Tuple of (is_valid, error_message).
        """
        if amount < min_amount:
            return False, f"金额不能小于 {min_amount}"

        # Check decimal places (max 2)
        if amount.as_tuple().exponent < -2:
            return False, "金额最多保留2位小数"

        return True, None

    @staticmethod
    def validate_frame_range(start: int, end: int, step: int = 1) -> tuple[bool, Optional[str]]:
        """
        Validate frame range.

        Args:
            start: Start frame.
            end: End frame.
            step: Frame step.

        Returns:
            Tuple of (is_valid, error_message).
        """
        if start < 0:
            return False, "起始帧不能为负数"

        if end < start:
            return False, "结束帧不能小于起始帧"

        if step <= 0:
            return False, "帧步长必须大于0"

        # Check reasonable range
        total_frames = (end - start + 1) // step
        if total_frames > 10000:
            return False, f"帧数过多 ({total_frames})，请检查设置"

        return True, None

    @staticmethod
    def validate_resolution(width: int, height: int) -> tuple[bool, Optional[str]]:
        """
        Validate resolution.

        Args:
            width: Width in pixels.
            height: Height in pixels.

        Returns:
            Tuple of (is_valid, error_message).
        """
        if width <= 0 or height <= 0:
            return False, "分辨率必须大于0"

        if width > 16384 or height > 16384:
            return False, "分辨率超过最大限制 (16384)"

        return True, None

    @staticmethod
    def validate_percentage(value: int) -> tuple[bool, Optional[str]]:
        """
        Validate percentage value (0-100).

        Args:
            value: Percentage value.

        Returns:
            Tuple of (is_valid, error_message).
        """
        if not 0 <= value <= 100:
            return False, "百分比必须在0-100之间"

        return True, None

    @staticmethod
    def validate_url(url: str) -> tuple[bool, Optional[str]]:
        """
        Validate URL format.

        Args:
            url: URL to validate.

        Returns:
            Tuple of (is_valid, error_message).
        """
        pattern = r"^https?://[^\s/$.?#].[^\s]*$"
        if not re.match(pattern, url):
            return False, "URL格式不正确"

        return True, None
