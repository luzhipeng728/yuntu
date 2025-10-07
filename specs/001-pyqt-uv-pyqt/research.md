# Research: Cloud Rendering Desktop Client

**Feature**: 001-pyqt-uv-pyqt
**Date**: 2025-10-04

## Research Areas

### 1. PyQt6 vs PyQt5 Selection

**Decision**: PyQt6

**Rationale**:
- PyQt6 uses Qt6 which has better performance and modern features
- Improved HiDPI support for cross-platform consistency
- Better type hints and Python 3.10+ integration
- Active development and long-term support from Qt Group
- Cleaner API (removed deprecated methods from Qt5)

**Alternatives Considered**:
- PyQt5: Mature but based on Qt5 which is in maintenance mode
- PySide6: Official Qt binding but PyQt6 has better documentation and community support for desktop apps

**Implementation Notes**:
- Use `PyQt6.QtWidgets` for all UI components
- Use `PyQt6.QtCore` for signals/slots and threading
- Use `PyQt6.QtGui` for icons, fonts, styling

### 2. UV Package Manager Configuration

**Decision**: Use uv for all dependency and environment management

**Rationale**:
- Extremely fast dependency resolution (10-100x faster than pip)
- Built-in virtual environment management
- Lockfile support for reproducible builds
- Compatible with pyproject.toml standard
- Single tool for project lifecycle (install, run, build)

**Project Setup**:
```toml
[project]
name = "cloud-render-client"
version = "0.1.0"
requires-python = ">=3.10"
dependencies = [
    "PyQt6>=6.6.0",
    "requests>=2.31.0",
    "platformdirs>=4.0.0",  # For cross-platform paths
]

[project.optional-dependencies]
dev = [
    "pytest>=7.4.0",
    "pytest-qt>=4.2.0",
    "pytest-mock>=3.12.0",
    "black>=23.0.0",
    "flake8>=6.1.0",
    "mypy>=1.7.0",
]

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"
```

**Commands**:
- `uv venv` - Create virtual environment
- `uv pip install -e .` - Install in editable mode
- `uv pip install -e ".[dev]"` - Install with dev dependencies
- `uv run python src/main.py` - Run application

### 3. QSS Styling Strategy

**Decision**: Separate QSS files with component-based organization

**Rationale**:
- QSS (Qt Style Sheets) similar to CSS, easy to maintain
- Dark theme matching screenshots requires centralized color palette
- Component-specific styles improve modularity
- Runtime theme switching possible

**File Structure**:
```
resources/styles/
├── main.qss          # Global styles, color palette, typography
└── components.qss    # Component-specific overrides
```

**Color Palette** (extracted from screenshots):
```qss
/* Main colors */
QWidget {
    background-color: #1a1a1a;  /* Main background */
    color: #e0e0e0;              /* Primary text */
}

/* Accent colors */
.primary-button {
    background-color: #00d4aa;   /* Teal/green primary */
    color: #ffffff;
}

.secondary-button {
    background-color: #2a2a2a;   /* Dark gray */
    color: #e0e0e0;
}

/* Status colors */
.status-completed { color: #00d4aa; }  /* Green */
.status-rendering { color: #4a9eff; }  /* Blue */
.status-failed { color: #ff6b6b; }     /* Red */
.status-paused { color: #ffa500; }     /* Orange */
.status-queued { color: #888888; }     /* Gray */

/* Sidebar */
.sidebar {
    background-color: #0f0f0f;
    border-right: 1px solid #2a2a2a;
}

/* Table */
QTableWidget {
    background-color: #1a1a1a;
    gridline-color: #2a2a2a;
    border: none;
}

QHeaderView::section {
    background-color: #0f0f0f;
    color: #888888;
    border: none;
    padding: 8px;
}
```

### 4. MVC Router Implementation Pattern

**Decision**: Custom Router with route registry and navigation stack

**Rationale**:
- Qt doesn't provide built-in routing like web frameworks
- Need declarative route definitions for maintainability
- Navigation history enables back/forward buttons
- Nested routes support settings subpages

**Router Architecture**:
```python
# router/router.py
class Router:
    def __init__(self, main_window):
        self.main_window = main_window
        self.history: List[str] = []
        self.current_index: int = -1
        self.routes: Dict[str, Type[BaseView]] = {}

    def register(self, path: str, view_class: Type[BaseView]):
        """Register a route with its view class"""
        self.routes[path] = view_class

    def navigate(self, path: str, **kwargs):
        """Navigate to a route, creating view instance"""
        if path not in self.routes:
            raise ValueError(f"Route not found: {path}")

        # Create view instance
        view_class = self.routes[path]
        view = view_class(parent=self.main_window, **kwargs)

        # Update history
        self.history = self.history[:self.current_index + 1]
        self.history.append(path)
        self.current_index += 1

        # Switch view in main window
        self.main_window.set_central_view(view)

    def back(self):
        """Navigate backwards in history"""
        if self.current_index > 0:
            self.current_index -= 1
            self.navigate(self.history[self.current_index])

    def forward(self):
        """Navigate forwards in history"""
        if self.current_index < len(self.history) - 1:
            self.current_index += 1
            self.navigate(self.history[self.current_index])

# router/routes.py
from router.router import Router
from views.screens import *

def register_routes(router: Router):
    # Main screens
    router.register("/login", LoginScreen)
    router.register("/render-jobs", RenderJobsScreen)
    router.register("/analysis", AnalysisScreen)
    router.register("/uploads", MyUploadsScreen)
    router.register("/downloads", MyDownloadsScreen)
    router.register("/account", AccountScreen)

    # Settings and nested routes
    router.register("/settings", SettingsScreen)
    router.register("/settings/software-config", SoftwareConfigScreen)
    router.register("/settings/software-config/add", AddConfigDialog)
```

### 5. Component-Based UI Development

**Decision**: Reusable component library with signal-based communication

**Rationale**:
- 20+ screens with repeated UI patterns (tables, forms, buttons)
- Components reduce code duplication by 60-70%
- Signal/slot pattern ensures loose coupling
- Components testable in isolation

**Key Components**:

1. **DataTable**: Sortable, filterable table for jobs/downloads
   - Signals: `row_clicked(int)`, `row_double_clicked(int)`, `selection_changed(List[int])`
   - Features: Custom column renderers, sort indicators, pagination support

2. **SearchBar**: Search input with icon and clear button
   - Signals: `search_changed(str)`, `search_submitted(str)`
   - Features: Debounced input, placeholder text, icon customization

3. **StatusBadge**: Colored label for job status
   - Props: `status: str`, `color: str`
   - Auto-styling based on status type

4. **ProgressBar**: Custom progress indicator
   - Props: `value: int`, `show_percentage: bool`, `color: str`
   - Features: Animated transitions, custom styling

5. **Sidebar**: Navigation menu with icons
   - Signals: `menu_item_clicked(str)`
   - Features: Active state highlighting, collapsible sections

### 6. Local Storage Strategy

**Decision**: SQLite for job history + JSON for app config

**Rationale**:
- SQLite: Built-in Python support, good for structured data (jobs, logs)
- JSON: Simple, human-readable for settings/preferences
- No network dependency for local features
- Easy migration to cloud sync later

**Storage Paths** (using platformdirs):
```python
from platformdirs import user_data_dir, user_config_dir, user_cache_dir

# macOS: ~/Library/Application Support/CloudRenderClient
# Windows: C:\Users\<user>\AppData\Local\CloudRenderClient
# Linux: ~/.local/share/CloudRenderClient
DATA_DIR = user_data_dir("CloudRenderClient", "盛世云图")

# Config: settings.json, auth_token.json
CONFIG_DIR = user_config_dir("CloudRenderClient", "盛世云图")

# Cache: downloaded renders, thumbnails
CACHE_DIR = user_cache_dir("CloudRenderClient", "盛世云图")
```

**Database Schema**:
```sql
-- Local job history for offline viewing
CREATE TABLE render_jobs (
    id TEXT PRIMARY KEY,
    scene_name TEXT NOT NULL,
    software TEXT,
    renderer TEXT,
    status TEXT,
    progress INTEGER,
    submitted_at TIMESTAMP,
    completed_at TIMESTAMP,
    cost REAL,
    sync_status TEXT  -- 'synced', 'pending', 'conflict'
);

CREATE TABLE render_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    job_id TEXT,
    timestamp TIMESTAMP,
    level TEXT,
    message TEXT,
    FOREIGN KEY (job_id) REFERENCES render_jobs(id)
);
```

### 7. Threading and Async Operations

**Decision**: QThread for background tasks, signals for UI updates

**Rationale**:
- PyQt requires all UI operations on main thread
- QThread integrates with Qt event loop
- Signals/slots thread-safe for communication
- Prevents UI freezing during uploads/downloads

**Thread Usage Patterns**:
```python
class UploadWorker(QThread):
    progress_updated = pyqtSignal(int)  # percentage
    upload_completed = pyqtSignal(dict)  # result
    upload_failed = pyqtSignal(str)     # error message

    def __init__(self, file_path: str):
        super().__init__()
        self.file_path = file_path

    def run(self):
        try:
            # Upload logic (runs in background thread)
            result = upload_file(self.file_path,
                                progress_callback=self.progress_updated.emit)
            self.upload_completed.emit(result)
        except Exception as e:
            self.upload_failed.emit(str(e))

# In View:
class UploadView(BaseView):
    def start_upload(self, file_path: str):
        self.worker = UploadWorker(file_path)
        self.worker.progress_updated.connect(self.update_progress_bar)
        self.worker.upload_completed.connect(self.on_upload_success)
        self.worker.upload_failed.connect(self.on_upload_error)
        self.worker.start()

    def update_progress_bar(self, percentage: int):
        # Safe: called on main thread via signal
        self.progress_bar.setValue(percentage)
```

### 8. API Client Architecture

**Decision**: Requests library with retry logic and token management

**Rationale**:
- Simple, mature HTTP client for Python
- Automatic JSON encoding/decoding
- Session support for connection pooling
- Easy to add retry logic and authentication

**API Service Pattern**:
```python
class APIService:
    BASE_URL = "https://api.example.com/v1"

    def __init__(self):
        self.session = requests.Session()
        self.token: Optional[str] = None

    def set_auth_token(self, token: str):
        self.token = token
        self.session.headers['Authorization'] = f'Bearer {token}'

    def get_jobs(self, status: Optional[str] = None) -> List[Dict]:
        params = {'status': status} if status else {}
        response = self.session.get(f'{self.BASE_URL}/jobs', params=params)
        response.raise_for_status()
        return response.json()['data']

    def submit_job(self, job_data: Dict) -> Dict:
        response = self.session.post(f'{self.BASE_URL}/jobs', json=job_data)
        response.raise_for_status()
        return response.json()
```

### 9. Environment Detection

**Decision**: Registry/file system scanning for software detection

**Rationale**:
- Detect Maya/Max/Blender installations automatically
- Plugin detection reduces user configuration
- Cross-platform support (Windows registry, macOS paths, Linux paths)

**Detection Strategy**:
- **Windows**: Check registry keys + common install paths
- **macOS**: Check `/Applications/` and `~/Applications/`
- **Linux**: Check `/usr/bin/`, `/opt/`, `~/.local/share/`

**Implementation**:
```python
class EnvironmentDetector:
    def detect_software(self) -> List[SoftwareInfo]:
        """Detect installed 3D software"""
        detected = []

        if sys.platform == 'win32':
            detected.extend(self._detect_windows())
        elif sys.platform == 'darwin':
            detected.extend(self._detect_macos())
        else:
            detected.extend(self._detect_linux())

        return detected

    def detect_plugins(self, software_path: str) -> List[PluginInfo]:
        """Detect plugins for given software installation"""
        # Scan plugin directories for each software type
        pass
```

### 10. Testing Strategy

**Decision**: pytest-qt for UI testing + pytest-mock for service mocking

**Rationale**:
- pytest-qt provides QtBot for simulating user interactions
- Mock external dependencies (API, file system)
- Test each layer independently (models, controllers, views)

**Test Structure**:
```python
# tests/unit/test_models.py
def test_render_job_validation():
    job = RenderJob(scene_name="", software="Maya")
    assert not job.is_valid()
    assert "scene_name" in job.errors

# tests/integration/test_job_submission.py
def test_submit_job_flow(qtbot, mocker):
    # Mock API service
    mock_api = mocker.patch('services.api_service.APIService')

    # Create controller and view
    controller = JobController()
    view = RenderJobsScreen(controller)
    qtbot.addWidget(view)

    # Simulate user actions
    view.scene_name_input.setText("test.ma")
    qtbot.mouseClick(view.submit_button, Qt.LeftButton)

    # Assert API was called
    mock_api.submit_job.assert_called_once()
    assert view.status_label.text() == "Job submitted"
```

## Research Validation

All technical decisions align with constitutional requirements:
- ✅ MVC separation maintained
- ✅ Component-based UI with reusable widgets
- ✅ Router-based navigation
- ✅ PyQt best practices (threading, memory management)
- ✅ Testable architecture
- ✅ QSS styling for pixel-perfect UI

No NEEDS CLARIFICATION items remain. All technology choices finalized and ready for Phase 1 design.
