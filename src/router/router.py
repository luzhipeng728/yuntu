"""Centralized routing system for navigation between views."""

from typing import Any, Callable, Dict, List, Optional, Type

from PyQt6.QtWidgets import QWidget

from src.views.base_view import BaseView


class Router:
    """
    Centralized router for managing navigation between views.

    Features:
    - Route registration with view classes
    - Navigation with history tracking
    - Back/forward navigation support
    - Nested route support
    """

    def __init__(self, main_window: Optional[QWidget] = None) -> None:
        """
        Initialize the router.

        Args:
            main_window: Main window widget that contains the view stack.
        """
        self.main_window = main_window
        self.routes: Dict[str, Type[BaseView]] = {}
        self.history: List[str] = []
        self.current_index: int = -1
        self._view_instances: Dict[str, BaseView] = {}

    def register(self, path: str, view_class: Type[BaseView]) -> None:
        """
        Register a route with its corresponding view class.

        Args:
            path: Route path (e.g., "/login", "/jobs", "/settings/software-config").
            view_class: View class to instantiate for this route.
        """
        self.routes[path] = view_class

    def navigate(self, path: str, **kwargs: Any) -> None:
        """
        Navigate to a route.

        Args:
            path: Route path to navigate to.
            **kwargs: Additional arguments to pass to the view constructor.

        Raises:
            ValueError: If route is not registered.
        """
        if path not in self.routes:
            raise ValueError(f"Route not found: {path}")

        # Get or create view instance
        if path in self._view_instances:
            view = self._view_instances[path]
        else:
            view_class = self.routes[path]
            # Create view instance - try with router first, fallback to parent only
            try:
                view = view_class(parent=self.main_window, router=self, **kwargs)
            except TypeError:
                # View doesn't accept router parameter
                view = view_class(parent=self.main_window, **kwargs)
            self._view_instances[path] = view

        # Update history
        # Remove any forward history if we're navigating from middle of history
        if self.current_index < len(self.history) - 1:
            self.history = self.history[: self.current_index + 1]

        self.history.append(path)
        self.current_index = len(self.history) - 1

        # Switch view in main window
        if self.main_window and hasattr(self.main_window, "set_central_view"):
            self.main_window.set_central_view(view)  # type: ignore

    def back(self) -> None:
        """Navigate to the previous view in history."""
        if self.can_go_back():
            self.current_index -= 1
            path = self.history[self.current_index]
            self._navigate_to_history_path(path)

    def forward(self) -> None:
        """Navigate to the next view in history."""
        if self.can_go_forward():
            self.current_index += 1
            path = self.history[self.current_index]
            self._navigate_to_history_path(path)

    def can_go_back(self) -> bool:
        """
        Check if back navigation is possible.

        Returns:
            True if can go back, False otherwise.
        """
        return self.current_index > 0

    def can_go_forward(self) -> bool:
        """
        Check if forward navigation is possible.

        Returns:
            True if can go forward, False otherwise.
        """
        return self.current_index < len(self.history) - 1

    def _navigate_to_history_path(self, path: str) -> None:
        """
        Navigate to a path from history without modifying history.

        Args:
            path: Route path to navigate to.
        """
        if path in self._view_instances:
            view = self._view_instances[path]
            if self.main_window and hasattr(self.main_window, "set_central_view"):
                self.main_window.set_central_view(view)  # type: ignore

    @property
    def current_route(self) -> Optional[str]:
        """
        Get the current route path.

        Returns:
            Current route path or None if no navigation has occurred.
        """
        if 0 <= self.current_index < len(self.history):
            return self.history[self.current_index]
        return None

    def clear_history(self) -> None:
        """Clear navigation history."""
        self.history = []
        self.current_index = -1

    def clear_cache(self) -> None:
        """Clear cached view instances."""
        self._view_instances = {}
