"""Verify all imports work correctly."""

import sys

def test_imports():
    """Test all module imports."""
    errors = []

    print("Testing imports...")

    # Test models
    try:
        from src.models import base_model, user, render_job, config, download, notification, transaction
        print("✓ Models imported successfully")
    except Exception as e:
        errors.append(f"Models import error: {e}")
        print(f"✗ Models import failed: {e}")

    # Test services
    try:
        from src.services import (
            api_service,
            auth_service,
            job_service,
            upload_service,
            download_service,
            environment_detector,
            storage_service
        )
        print("✓ Services imported successfully")
    except Exception as e:
        errors.append(f"Services import error: {e}")
        print(f"✗ Services import failed: {e}")

    # Test views
    try:
        from src.views import base_view
        from src.views.screens import (
            login_screen,
            main_window,
            render_jobs_screen,
            job_detail_screen,
            my_uploads_screen,
            my_downloads_screen,
            analysis_screen
        )
        from src.views.dialogs import settings_dialog
        print("✓ Views imported successfully")
    except Exception as e:
        errors.append(f"Views import error: {e}")
        print(f"✗ Views import failed: {e}")

    # Test components
    try:
        from src.views.components import (
            data_table,
            search_bar,
            dropdown,
            progress_bar,
            status_badge,
            card,
            sidebar,
            header,
            pagination,
            modal
        )
        print("✓ Components imported successfully")
    except Exception as e:
        errors.append(f"Components import error: {e}")
        print(f"✗ Components import failed: {e}")

    # Test router
    try:
        from src.router import router, routes
        print("✓ Router imported successfully")
    except Exception as e:
        errors.append(f"Router import error: {e}")
        print(f"✗ Router import failed: {e}")

    # Test utils
    try:
        from src.utils import validators, formatters, constants, logger
        print("✓ Utils imported successfully")
    except Exception as e:
        errors.append(f"Utils import error: {e}")
        print(f"✗ Utils import failed: {e}")

    print("\n" + "="*50)
    if errors:
        print(f"❌ Found {len(errors)} error(s):")
        for error in errors:
            print(f"  - {error}")
        return False
    else:
        print("✅ All imports successful!")
        return True

if __name__ == "__main__":
    success = test_imports()
    sys.exit(0 if success else 1)
