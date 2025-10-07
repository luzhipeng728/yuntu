"""Authentication service for user login and session management."""

from typing import Dict, List, Optional

from src.models.user import Device, SubAccount, User
from src.services.api_service import APIService


class AuthService:
    """
    Authentication service handling user authentication and session management.

    Features:
    - SMS-based login
    - WeChat login
    - Token refresh
    - Sub-account management
    - Device session management
    """

    def __init__(self, api_service: APIService) -> None:
        """
        Initialize authentication service.

        Args:
            api_service: Base API service instance.
        """
        self.api = api_service
        self.current_user: Optional[User] = None

    def send_sms_code(self, phone: str) -> bool:
        """
        Send SMS verification code.

        Args:
            phone: Phone number to send code to.

        Returns:
            True if code sent successfully.

        Raises:
            requests.RequestException: If API request fails.
        """
        response = self.api.post("auth/sms/send", {"phone": phone})
        return response.get("success", False)

    def login_with_sms(self, phone: str, code: str) -> User:
        """
        Login with phone and SMS code.

        Args:
            phone: Phone number.
            code: SMS verification code.

        Returns:
            Authenticated user object.

        Raises:
            requests.RequestException: If API request fails.
            ValueError: If login fails.
        """
        response = self.api.post("auth/login/sms", {"phone": phone, "code": code})

        if not response.get("success"):
            raise ValueError(response.get("message", "登录失败"))

        # Set access token
        access_token = response["data"]["access_token"]
        self.api.set_token(access_token)

        # Parse user data
        user_data = response["data"]["user"]
        self.current_user = User.from_dict(user_data)

        return self.current_user

    def login_with_wechat(self, code: str) -> User:
        """
        Login with WeChat authorization code.

        Args:
            code: WeChat authorization code.

        Returns:
            Authenticated user object.

        Raises:
            requests.RequestException: If API request fails.
            ValueError: If login fails.
        """
        response = self.api.post("auth/login/wechat", {"code": code})

        if not response.get("success"):
            raise ValueError(response.get("message", "微信登录失败"))

        # Set access token
        access_token = response["data"]["access_token"]
        self.api.set_token(access_token)

        # Parse user data
        user_data = response["data"]["user"]
        self.current_user = User.from_dict(user_data)

        return self.current_user

    def refresh_token(self, refresh_token: str) -> str:
        """
        Refresh access token.

        Args:
            refresh_token: Refresh token.

        Returns:
            New access token.

        Raises:
            requests.RequestException: If API request fails.
        """
        response = self.api.post("auth/refresh", {"refresh_token": refresh_token})

        if not response.get("success"):
            raise ValueError(response.get("message", "令牌刷新失败"))

        access_token = response["data"]["access_token"]
        self.api.set_token(access_token)

        return access_token

    def logout(self) -> None:
        """
        Logout current user.

        Raises:
            requests.RequestException: If API request fails.
        """
        self.api.post("auth/logout", {})
        self.api.clear_token()
        self.current_user = None

    def get_current_user(self) -> Optional[User]:
        """
        Get current authenticated user.

        Returns:
            Current user or None if not authenticated.
        """
        return self.current_user

    def update_profile(
        self, nickname: Optional[str] = None, avatar_url: Optional[str] = None
    ) -> User:
        """
        Update user profile.

        Args:
            nickname: New nickname.
            avatar_url: New avatar URL.

        Returns:
            Updated user object.

        Raises:
            requests.RequestException: If API request fails.
        """
        data = {}
        if nickname is not None:
            data["nickname"] = nickname
        if avatar_url is not None:
            data["avatar_url"] = avatar_url

        response = self.api.put("user/profile", data)

        if not response.get("success"):
            raise ValueError(response.get("message", "更新失败"))

        user_data = response["data"]
        self.current_user = User.from_dict(user_data)

        return self.current_user

    def get_sub_accounts(self) -> List[SubAccount]:
        """
        Get list of sub-accounts.

        Returns:
            List of sub-account objects.

        Raises:
            requests.RequestException: If API request fails.
        """
        response = self.api.get("user/sub-accounts")

        if not response.get("success"):
            raise ValueError(response.get("message", "获取子账号失败"))

        sub_accounts = []
        for item in response["data"]:
            sub_accounts.append(SubAccount.from_dict(item))

        return sub_accounts

    def create_sub_account(
        self, nickname: str, phone: str, permissions: Dict[str, any]
    ) -> SubAccount:
        """
        Create a new sub-account.

        Args:
            nickname: Sub-account nickname.
            phone: Sub-account phone number.
            permissions: Permissions dictionary.

        Returns:
            Created sub-account object.

        Raises:
            requests.RequestException: If API request fails.
        """
        data = {"nickname": nickname, "phone": phone, "permissions": permissions}

        response = self.api.post("user/sub-accounts", data)

        if not response.get("success"):
            raise ValueError(response.get("message", "创建子账号失败"))

        return SubAccount.from_dict(response["data"])

    def get_devices(self) -> List[Device]:
        """
        Get list of logged-in devices.

        Returns:
            List of device objects.

        Raises:
            requests.RequestException: If API request fails.
        """
        response = self.api.get("user/devices")

        if not response.get("success"):
            raise ValueError(response.get("message", "获取设备列表失败"))

        devices = []
        for item in response["data"]:
            devices.append(Device.from_dict(item))

        return devices

    def logout_device(self, device_id: str) -> None:
        """
        Logout a specific device.

        Args:
            device_id: Device ID to logout.

        Raises:
            requests.RequestException: If API request fails.
        """
        response = self.api.delete(f"user/devices/{device_id}")

        if not response.get("success"):
            raise ValueError(response.get("message", "设备登出失败"))
