#!/usr/bin/env python3
"""Test navigation to all pages."""

import sys
from pathlib import Path

# Add src to path
src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))

from PyQt6.QtWidgets import QApplication

from router.router import Router
from router.routes import register_routes

def test_navigation():
    """Test navigation to all registered routes."""
    app = QApplication(sys.argv)

    # Create router
    router = Router()
    register_routes(router)

    # Create a dummy main window
    from PyQt6.QtWidgets import QWidget
    main_window = QWidget()
    router.main_window = main_window

    # Test routes
    test_routes = [
        "/jobs",
        "/analysis",
        "/uploads",
        "/downloads",
        "/profile",
        "/balance",
        "/first-charge",
        "/customer-service",
        "/notifications",
        "/sub-accounts",
        "/verification",
        "/security",
    ]

    print("Testing navigation to all pages...\n")

    failed = []
    for route in test_routes:
        try:
            router.navigate(route)
            print(f"✅ {route:25s} - Success")
        except Exception as e:
            print(f"❌ {route:25s} - Failed: {e}")
            failed.append((route, str(e)))

    print("\n" + "="*60)
    if failed:
        print(f"\n❌ {len(failed)} routes failed:")
        for route, error in failed:
            print(f"  - {route}: {error}")
        return 1
    else:
        print(f"\n✅ All {len(test_routes)} routes working!")
        return 0

if __name__ == "__main__":
    sys.exit(test_navigation())
