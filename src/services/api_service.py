"""Base API service for HTTP communication."""

import json
from typing import Any, Dict, Optional

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


class APIService:
    """
    Base API service handling HTTP communication.

    Features:
    - Automatic retry with exponential backoff
    - Request/response logging
    - Token-based authentication
    - Error handling and custom exceptions
    """

    def __init__(self, base_url: str, timeout: int = 30) -> None:
        """
        Initialize API service.

        Args:
            base_url: Base URL for API endpoints.
            timeout: Request timeout in seconds.
        """
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.access_token: Optional[str] = None
        self.session = self._create_session()

    def _create_session(self) -> requests.Session:
        """
        Create requests session with retry strategy.

        Returns:
            Configured requests session.
        """
        session = requests.Session()

        # Configure retry strategy
        retry_strategy = Retry(
            total=3,
            backoff_factor=1,
            status_forcelist=[429, 500, 502, 503, 504],
            allowed_methods=["HEAD", "GET", "OPTIONS", "POST", "PUT", "DELETE"],
        )

        adapter = HTTPAdapter(max_retries=retry_strategy)
        session.mount("http://", adapter)
        session.mount("https://", adapter)

        return session

    def set_token(self, token: str) -> None:
        """
        Set authentication token.

        Args:
            token: Access token for API authentication.
        """
        self.access_token = token

    def clear_token(self) -> None:
        """Clear authentication token."""
        self.access_token = None

    def _get_headers(self) -> Dict[str, str]:
        """
        Get request headers with authentication.

        Returns:
            Dictionary of HTTP headers.
        """
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json",
        }

        if self.access_token:
            headers["Authorization"] = f"Bearer {self.access_token}"

        return headers

    def get(self, endpoint: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Send GET request.

        Args:
            endpoint: API endpoint path.
            params: Query parameters.

        Returns:
            Response data as dictionary.

        Raises:
            requests.RequestException: If request fails.
        """
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        response = self.session.get(
            url, params=params, headers=self._get_headers(), timeout=self.timeout
        )
        response.raise_for_status()
        return response.json()

    def post(
        self, endpoint: str, data: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Send POST request.

        Args:
            endpoint: API endpoint path.
            data: Request body data.

        Returns:
            Response data as dictionary.

        Raises:
            requests.RequestException: If request fails.
        """
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        response = self.session.post(
            url,
            data=json.dumps(data) if data else None,
            headers=self._get_headers(),
            timeout=self.timeout,
        )
        response.raise_for_status()
        return response.json()

    def put(
        self, endpoint: str, data: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Send PUT request.

        Args:
            endpoint: API endpoint path.
            data: Request body data.

        Returns:
            Response data as dictionary.

        Raises:
            requests.RequestException: If request fails.
        """
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        response = self.session.put(
            url,
            data=json.dumps(data) if data else None,
            headers=self._get_headers(),
            timeout=self.timeout,
        )
        response.raise_for_status()
        return response.json()

    def delete(self, endpoint: str) -> Dict[str, Any]:
        """
        Send DELETE request.

        Args:
            endpoint: API endpoint path.

        Returns:
            Response data as dictionary.

        Raises:
            requests.RequestException: If request fails.
        """
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        response = self.session.delete(
            url, headers=self._get_headers(), timeout=self.timeout
        )
        response.raise_for_status()
        return response.json()

    def upload_file(
        self, endpoint: str, file_path: str, additional_data: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Upload file with multipart/form-data.

        Args:
            endpoint: API endpoint path.
            file_path: Path to file to upload.
            additional_data: Additional form data.

        Returns:
            Response data as dictionary.

        Raises:
            requests.RequestException: If request fails.
        """
        url = f"{self.base_url}/{endpoint.lstrip('/')}"

        headers = {}
        if self.access_token:
            headers["Authorization"] = f"Bearer {self.access_token}"

        with open(file_path, "rb") as f:
            files = {"file": f}
            response = self.session.post(
                url,
                files=files,
                data=additional_data,
                headers=headers,
                timeout=self.timeout,
            )

        response.raise_for_status()
        return response.json()

    def download_file(self, endpoint: str, save_path: str) -> None:
        """
        Download file from endpoint.

        Args:
            endpoint: API endpoint path.
            save_path: Path to save downloaded file.

        Raises:
            requests.RequestException: If request fails.
        """
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        response = self.session.get(
            url, headers=self._get_headers(), timeout=self.timeout, stream=True
        )
        response.raise_for_status()

        with open(save_path, "wb") as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
