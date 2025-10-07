# Tasks: Cloud Rendering Desktop Client

**Input**: Design documents from `/Users/luzhipeng/projects/modal_maya/maya_pyqt/specs/001-pyqt-uv-pyqt/`
**Prerequisites**: plan.md, research.md, data-model.md, contracts/, quickstart.md

## Path Conventions
- **Project root**: `/Users/luzhipeng/projects/modal_maya/maya_pyqt/`
- **Source**: `src/` at repository root
- **Tests**: `tests/` at repository root
- **Resources**: `resources/` at repository root

## Phase 3.1: Project Setup & Foundation

- [x] T001 [P] Initialize uv project with pyproject.toml in repository root
  - Create `pyproject.toml` with project metadata, dependencies (PyQt6>=6.6.0, requests>=2.31.0, platformdirs>=4.0.0)
  - Create `.python-version` file with `3.10`
  - Add dev dependencies: pytest>=7.4.0, pytest-qt>=4.2.0, pytest-mock>=3.12.0, black>=23.0.0, flake8>=6.1.0, mypy>=1.7.0
  - Create `README.md` with setup instructions

- [x] T002 [P] Create project directory structure
  - Create all directories from plan.md: `src/models/`, `src/views/components/`, `src/views/screens/`, `src/views/dialogs/`, `src/controllers/`, `src/router/`, `src/services/`, `src/utils/`
  - Create `resources/icons/`, `resources/images/`, `resources/styles/`
  - Create `tests/unit/`, `tests/integration/`, `tests/fixtures/`
  - Add `__init__.py` to all Python package directories

- [x] T003 [P] Set up linting and formatting configuration
  - Create `.flake8` config with line length 100, exclude patterns
  - Create `pyproject.toml` section for black with line-length=100
  - Create `mypy.ini` with strict type checking settings
  - Create `.gitignore` with Python, PyQt, IDE patterns

- [x] T004 Initialize SQLite database schema in src/services/storage_service.py
  - Implement database schema from data-model.md (render_jobs, assets, render_logs, software_configs tables)
  - Add migration support for future schema changes
  - Create `init_db()` function to set up database on first run
  - Store database in platformdirs.user_data_dir("CloudRenderClient")

- [x] T005 [P] Create Qt resource files in resources/
  - Create `resources/styles/main.qss` with dark theme colors from research.md
  - Create `resources/styles/components.qss` for component-specific styles
  - Create `resources/resources.qrc` listing all QSS files and future icons
  - Add build script to compile .qrc to Python: `pyside6-rcc resources/resources.qrc -o src/resources_rc.py`

## Phase 3.2: Base Classes & Foundation

- [x] T006 Implement BaseModel in src/models/base_model.py
  - Inherit from QObject for signal support
  - Add `changed = pyqtSignal()` for change notification
  - Implement `validate() -> List[str]` abstract method
  - Implement `is_valid() -> bool` method
  - Implement `to_dict() -> Dict[str, Any]` serialization
  - Implement `@classmethod from_dict(cls, data: Dict) -> Self` deserialization
  - Add comprehensive docstrings and type hints

- [x] T007 Implement BaseView in src/views/base_view.py
  - Inherit from QWidget
  - Define lifecycle signals: `initialized`, `shown`, `hidden`, `destroyed`
  - Implement template methods: `on_init()`, `on_show()`, `on_hide()`
  - Add `apply_styles()` method to load QSS
  - Add `set_loading(is_loading: bool)` for loading states
  - Include proper type hints and documentation

- [x] T008 Implement BaseController in src/controllers/base_controller.py
  - Store reference to Router for navigation
  - Provide `navigate(path: str, **kwargs)` helper method
  - Add `show_error(message: str)` and `show_success(message: str)` for user feedback
  - Implement `cleanup()` method for resource disposal
  - Add type hints and documentation

- [x] T009 Implement Router in src/router/router.py
  - Create Router class with route registry `Dict[str, Type[BaseView]]`
  - Implement `register(path: str, view_class: Type[BaseView])`
  - Implement `navigate(path: str, **kwargs)` with history tracking
  - Implement `back()` and `forward()` navigation
  - Add `current_route: str` property
  - Maintain navigation history as `List[str]`

- [x] T010 Create route definitions in src/router/routes.py
  - Define all route paths as constants (LOGIN_ROUTE, JOBS_ROUTE, etc.)
  - Implement `register_routes(router: Router)` function
  - Map routes to view classes (to be implemented later)
  - Add documentation for each route

## Phase 3.3: Models & Data Layer

- [ ] T011 [P] Implement User model in src/models/user.py
  - Create User dataclass with fields from data-model.md
  - Inherit from BaseModel
  - Implement phone validation (pattern `1[3-9]\d{9}`)
  - Implement nickname length validation (1-20 chars)
  - Implement balance >= 0 validation
  - Add VerificationStatus enum (NONE, INDIVIDUAL, ENTERPRISE)

- [ ] T012 [P] Implement SubAccount model in src/models/user.py
  - Create SubAccount dataclass with fields from data-model.md
  - Create SubAccountPermissions nested dataclass
  - Implement cost_quota >= 0 validation
  - Implement task_quota > 0 validation
  - Add AccountStatus enum (ACTIVE, FROZEN)

- [ ] T013 [P] Implement Device model in src/models/user.py
  - Create Device dataclass with fields from data-model.md
  - Implement IP address validation (IPv4/IPv6)
  - Add `is_current` flag logic

- [ ] T014 [P] Implement RenderJob model in src/models/render_job.py
  - Create RenderJob dataclass with all fields from data-model.md
  - Create RenderConfig nested dataclass
  - Implement JobStatus enum with all states
  - Implement progress validation (0-100)
  - Implement `can_transition_to(new_status: JobStatus) -> bool` method
  - Implement `update_status(new_status: JobStatus)` with validation
  - Add state transition logic from data-model.md

- [ ] T015 [P] Implement Asset model in src/models/render_job.py
  - Create Asset dataclass with fields from data-model.md
  - Add AssetType enum (SCENE, TEXTURE, MODEL, CACHE, OTHER)
  - Add UploadStatus enum (PENDING, UPLOADING, UPLOADED, FAILED)
  - Implement file_size > 0 validation
  - Implement upload_progress 0-100 validation

- [ ] T016 [P] Implement RenderLog model in src/models/render_job.py
  - Create RenderLog dataclass
  - Add LogLevel enum (DEBUG, INFO, WARNING, ERROR)
  - Implement message max length validation (5000 chars)

- [ ] T017 [P] Implement SoftwareConfig model in src/models/config.py
  - Create SoftwareConfig dataclass
  - Create PluginInfo nested dataclass
  - Implement config_name uniqueness validation
  - Implement version string validation

- [ ] T018 [P] Implement Download model in src/models/download.py
  - Create Download dataclass with all fields
  - Add DownloadStatus enum (AVAILABLE, DOWNLOADING, DOWNLOADED, FAILED)
  - Implement resource_size > 0 validation
  - Implement download_progress 0-100 validation

- [ ] T019 [P] Implement Notification model in src/models/notification.py
  - Create Notification dataclass
  - Add NotificationType enum (JOB_PROGRESS, JOB_COMPLETE, JOB_FAILED, SECURITY_ALERT, ACCOUNT_UPDATE)
  - Implement title max 100 chars validation
  - Implement message max 500 chars validation

- [ ] T020 [P] Implement Transaction model in src/models/transaction.py
  - Create Transaction dataclass
  - Add TransactionType enum (CHARGE, RENDER_COST, REFUND)
  - Implement amount != 0 validation
  - Implement balance calculation validation

- [ ] T021 [P] Implement AppSettings model in src/models/config.py
  - Create AppSettings dataclass with all local settings
  - Implement download_path writable directory validation
  - Implement cache_size_limit_mb > 100 validation
  - Add default values from data-model.md

## Phase 3.4: Services & API Layer

- [ ] T022 [P] Implement APIService base in src/services/api_service.py
  - Create APIService class with requests.Session
  - Implement `set_auth_token(token: str)` method
  - Implement `_request(method, endpoint, **kwargs)` with error handling
  - Add retry logic for network errors (max 3 retries)
  - Implement response JSON parsing
  - Add comprehensive logging

- [ ] T023 [P] Implement AuthService in src/services/api_service.py
  - Extend APIService
  - Implement `login_with_phone(phone: str, code: str, auto_login_days: int) -> Dict`
  - Implement `login_with_wechat(qr_code_id: str, phone: str, code: str) -> Dict`
  - Implement `logout() -> None`
  - Implement `get_devices() -> List[Device]`
  - Implement `logout_device(device_id: str) -> None`

- [ ] T024 [P] Implement JobService in src/services/api_service.py
  - Extend APIService
  - Implement `get_jobs(status=None, start_date=None, end_date=None, search=None, **kwargs) -> List[RenderJob]`
  - Implement `submit_job(job_data: Dict) -> RenderJob`
  - Implement `get_job_details(job_id: str) -> RenderJob`
  - Implement `update_job_status(job_id: str, status: str) -> None`
  - Implement `delete_job(job_id: str, delete_cloud_data: bool) -> None`
  - Implement `get_job_logs(job_id: str, level=None, since=None) -> List[RenderLog]`

- [ ] T025 [P] Implement StorageService in src/services/storage_service.py
  - Implement local SQLite operations using schema from T004
  - Implement `save_job_local(job: RenderJob) -> None`
  - Implement `get_jobs_local(filters: Dict) -> List[RenderJob]`
  - Implement `save_config(key: str, value: Any) -> None`
  - Implement `get_config(key: str, default=None) -> Any`
  - Implement `save_app_settings(settings: AppSettings) -> None`
  - Implement `get_app_settings() -> AppSettings`
  - Use platformdirs for cross-platform paths

- [ ] T026 [P] Implement UploadService in src/services/upload_service.py
  - Create UploadWorker(QThread) for background uploads
  - Emit signals: `progress_updated(int)`, `upload_completed(dict)`, `upload_failed(str)`
  - Implement chunked file upload with progress tracking
  - Implement pause/resume functionality
  - Handle network interruptions gracefully

- [ ] T027 [P] Implement DownloadService in src/services/download_service.py
  - Create DownloadWorker(QThread) for background downloads
  - Emit signals: `progress_updated(int)`, `download_completed(str)`, `download_failed(str)`
  - Implement chunked download with progress tracking
  - Implement pause/resume with partial file support
  - Verify file integrity after download (checksums)

- [ ] T028 [P] Implement EnvironmentDetector in src/services/env_detector.py
  - Implement `detect_software() -> List[SoftwareInfo]` for Windows (registry), macOS (/Applications), Linux (/usr/bin, /opt)
  - Implement `detect_plugins(software_path: str) -> List[PluginInfo]`
  - Scan common plugin directories for each software type
  - Return structured data with software name, version, path

## Phase 3.5: Utility Modules

- [ ] T029 [P] Implement validators in src/utils/validators.py
  - Implement `validate_phone(phone: str) -> bool` with regex pattern
  - Implement `validate_email(email: str) -> bool`
  - Implement `validate_ip(ip: str) -> bool` for IPv4/IPv6
  - Implement `validate_path(path: str, must_exist: bool) -> bool`
  - Implement `validate_version(version: str) -> bool` for semver

- [ ] T030 [P] Implement formatters in src/utils/formatters.py
  - Implement `format_file_size(bytes: int) -> str` (KB, MB, GB)
  - Implement `format_duration(seconds: int) -> str` (HH:MM:SS)
  - Implement `format_currency(amount: Decimal) -> str` (CNY with 2 decimals)
  - Implement `format_datetime(dt: datetime, format: str) -> str`
  - Implement `format_phone(phone: str) -> str` (mask middle digits: 138****1234)

- [ ] T031 [P] Define constants in src/utils/constants.py
  - Define all JobStatus values as constants
  - Define color palette from research.md (PRIMARY_GREEN, ERROR_RED, etc.)
  - Define API endpoints base URL
  - Define database schema version
  - Define default settings values

- [ ] T032 [P] Configure logging in src/utils/logger.py
  - Set up Python logging with file and console handlers
  - Log to platformdirs.user_log_dir("CloudRenderClient")
  - Implement log rotation (max 10MB per file, keep 5 files)
  - Add different log levels for debug vs production
  - Format logs with timestamp, level, module, message

## Phase 3.6: UI Components (Reusable Widgets)

- [ ] T033 [P] Implement DataTable component in src/views/components/data_table.py
  - Extend QTableWidget
  - Implement sortable columns (click header to sort)
  - Implement filterable rows
  - Add custom column renderers (progress bars, status badges)
  - Emit signals: `row_clicked(int)`, `row_double_clicked(int)`, `selection_changed(List[int])`
  - Support pagination with page size selector
  - Apply component QSS styling

- [ ] T034 [P] Implement SearchBar component in src/views/components/search_bar.py
  - Extend QLineEdit with search icon
  - Implement debounced input (500ms delay)
  - Add clear button (X icon)
  - Emit signals: `search_changed(str)`, `search_submitted(str)`
  - Support placeholder text
  - Apply component QSS styling

- [ ] T035 [P] Implement Dropdown component in src/views/components/dropdown.py
  - Extend QComboBox
  - Support custom item rendering (icons + text)
  - Emit signal: `selection_changed(str)`
  - Apply dark theme styling from QSS
  - Support disabled state

- [ ] T036 [P] Implement ProgressBar component in src/views/components/progress_bar.py
  - Extend QProgressBar
  - Support percentage display (show_percentage: bool)
  - Support custom colors (default, success, warning, error)
  - Implement smooth animated transitions
  - Apply component QSS styling

- [ ] T037 [P] Implement StatusBadge component in src/views/components/status_badge.py
  - Extend QLabel
  - Auto-style based on status type (completed=green, rendering=blue, failed=red, paused=orange, queued=gray)
  - Support rounded corners
  - Apply component QSS styling

- [ ] T038 [P] Implement Card component in src/views/components/card.py
  - Extend QFrame
  - Provide container with padding and shadow
  - Support header section (optional)
  - Support footer section (optional)
  - Apply component QSS styling

- [ ] T039 [P] Implement Sidebar component in src/views/components/sidebar.py
  - Extend QWidget with vertical layout
  - Display menu items with icons and labels
  - Highlight active menu item
  - Emit signal: `menu_item_clicked(str)` with route path
  - Support collapsible sections
  - Apply component QSS styling

- [ ] T040 [P] Implement Header component in src/views/components/header.py
  - Extend QWidget with horizontal layout
  - Display user avatar (circular)
  - Display username and balance
  - Include notification bell icon with badge count
  - Include customer service button
  - Include settings gear icon
  - Emit signals for button clicks
  - Apply component QSS styling

- [ ] T041 [P] Implement Pagination component in src/views/components/pagination.py
  - Extend QWidget with horizontal layout
  - Display page numbers with prev/next buttons
  - Show "共 X 条" total count
  - Include page jump input
  - Emit signal: `page_changed(int)`
  - Apply component QSS styling

- [ ] T042 [P] Implement Modal base in src/views/components/modal.py
  - Extend QDialog
  - Provide dark overlay background
  - Support close button (X)
  - Implement `show_modal()` and `close_modal()` methods
  - Center on parent window
  - Apply component QSS styling

## Phase 3.7: Screens & Main UI

- [ ] T043 Implement LoginScreen in src/views/screens/login_screen.py
  - Extend BaseView
  - Create phone input field with validation
  - Create verification code input (6 digits)
  - Create "获取验证码" button with 60s cooldown
  - Create "30天自动登录" checkbox
  - Create "登录" button
  - Add WeChat QR code login option
  - Emit signal: `login_requested(phone: str, code: str, auto_login: bool)`
  - Apply QSS styling to match screenshot
  - Add logo and branding

- [ ] T044 Implement MainWindow in src/views/screens/main_window.py
  - Extend QMainWindow
  - Add Sidebar component on left
  - Add Header component at top
  - Create central QStackedWidget for view switching
  - Integrate Router to switch views
  - Handle window close event (minimize to tray if enabled)
  - Apply main window QSS styling
  - Set window title and icon

- [ ] T045 Implement RenderJobsScreen in src/views/screens/render_jobs_screen.py
  - Extend BaseView
  - Add DataTable component with columns from screenshot (场景名, 作业ID, 状态, 完成进度, 渲染中, 帧范围)
  - Add SearchBar component
  - Add status filter Dropdown
  - Add time range filter ("最近一个月" dropdown)
  - Implement right-click context menu (pause, cancel, view details, delete)
  - Emit signals for job operations
  - Load jobs on view shown
  - Implement real-time updates (poll every 3 seconds)
  - Apply QSS styling to match screenshot exactly

- [ ] T046 Implement AnalysisScreen in src/views/screens/analysis_screen.py
  - Extend BaseView
  - Add DataTable component for analytics list
  - Match screenshot layout (分析列表 tab)
  - Apply QSS styling

- [ ] T047 Implement MyUploadsScreen in src/views/screens/my_uploads_screen.py
  - Extend BaseView
  - Add DataTable showing upload history
  - Display upload status and progress
  - Match screenshot layout (我的上传 tab)
  - Apply QSS styling

- [ ] T048 Implement MyDownloadsScreen in src/views/screens/my_downloads_screen.py
  - Extend BaseView
  - Add DataTable with columns (项目, 资产大小, 资产数量, 等级, 类型, 开始时间, 结束时间)
  - Add time range filter dropdown
  - Add search bar for filtering
  - Add right-click context menu (download, open folder, delete)
  - Implement empty state (暂无下载作业 with icon)
  - Match screenshot layout exactly
  - Apply QSS styling

- [ ] T049 Implement AccountScreen in src/views/screens/account_screen.py
  - Extend BaseView
  - Create tabbed interface (个人资料, 费用, 子账号管理, 实名认证)
  - Profile tab: avatar, nickname, phone, WeChat ID edit form
  - Balance tab: current balance, recharge button, transaction history table
  - Sub-accounts tab: sub-account list with add/edit/freeze buttons
  - Verification tab: ID upload or business license upload forms
  - Apply QSS styling

- [ ] T050 Implement SettingsScreen in src/views/screens/settings_screen.py
  - Extend BaseView
  - Create left sidebar with sections (通用设置, 软件插件配置, 插件管理, 渲染设置, 下载设置, 网络设置, 计划任务, 高级设置)
  - Right panel shows settings for selected section
  - General settings: startup options, tray settings, cache settings
  - Notification settings: enable/disable, sound effects
  - Download settings: path selector, auto-download checkbox
  - Help center: tutorials, FAQ
  - Version management: auto-update, check for updates button
  - Match screenshot layout (settings sidebar)
  - Apply QSS styling

- [ ] T051 Implement SoftwareConfigScreen in src/views/screens/software_config_screen.py
  - Extend BaseView
  - Left panel: software type list (Maya, 3ds Max, Houdini, Cinema 4D, Blender, Unreal Engine)
  - Right panel: configuration cards grid
  - Each card shows: config name, software version, plugin list
  - "+ 添加配置" button in top right
  - Implement card layout matching screenshot (aaa, YTKJ_Ice, YTKJ_Wolf, lang-test2-linux, wolf-tets1)
  - Apply QSS styling to match screenshot exactly

## Phase 3.8: Dialogs

- [ ] T052 Implement RenderDetailDialog in src/views/dialogs/render_detail_dialog.py
  - Extend Modal base
  - Create tabbed interface (详情, 预览, 日志)
  - Details tab: job info, cost breakdown, parameters
  - Preview tab: first frame image display, frame playback controls
  - Logs tab: log viewer with level filter, export button
  - Apply QSS styling

- [ ] T053 [P] Implement DateRangeDialog in src/views/dialogs/date_range_dialog.py
  - Extend Modal base
  - Add start date picker
  - Add end date picker
  - Add quick select buttons (最近一周, 最近一个月, 最近三个月)
  - Emit signal: `date_range_selected(start: date, end: date)`
  - Match screenshot for time range picker
  - Apply QSS styling

- [ ] T054 [P] Implement ConfirmDialog in src/views/dialogs/confirm_dialog.py
  - Extend Modal base
  - Display message text
  - Show OK and Cancel buttons
  - Emit signal: `confirmed(bool)`
  - Apply QSS styling

- [ ] T055 Implement AddConfigDialog in src/views/dialogs/add_config_dialog.py
  - Extend Modal base
  - Create form: config name input, software dropdown, version dropdown
  - Plugin list with add/remove buttons
  - Each plugin: name input, version input
  - Save button to submit
  - Match screenshot for "添加配置" dialog
  - Apply QSS styling

- [ ] T056 [P] Implement FeedbackDialog in src/views/dialogs/feedback_dialog.py
  - Extend Modal base
  - Add feedback type dropdown (feature request, bug report)
  - Add description text area
  - Add screenshot upload button
  - Add attachment upload button
  - Submit button
  - Apply QSS styling

## Phase 3.9: Controllers

- [ ] T057 Implement AuthController in src/controllers/auth_controller.py
  - Extend BaseController
  - Inject AuthService and StorageService
  - Implement `login(phone: str, code: str, auto_login_days: int) -> None`
  - Save auth token to local storage on success
  - Implement `logout() -> None`
  - Clear auth token from storage
  - Implement `check_auto_login() -> bool` to check stored token
  - Navigate to login or main window based on auth state

- [ ] T058 Implement JobController in src/controllers/job_controller.py
  - Extend BaseController
  - Inject JobService and StorageService
  - Implement `load_jobs(filters: Dict) -> List[RenderJob]`
  - Cache jobs locally using StorageService
  - Implement `submit_job(job_data: Dict) -> None`
  - Implement `pause_job(job_id: str) -> None`
  - Implement `resume_job(job_id: str) -> None`
  - Implement `cancel_job(job_id: str) -> None`
  - Implement `delete_job(job_id: str, delete_cloud: bool) -> None`
  - Handle errors with user-friendly messages

- [ ] T059 Implement AccountController in src/controllers/account_controller.py
  - Extend BaseController
  - Inject APIService and StorageService
  - Implement `get_user_profile() -> User`
  - Implement `update_profile(data: Dict) -> None`
  - Implement `get_balance() -> Decimal`
  - Implement `get_transactions(filters: Dict) -> List[Transaction]`
  - Implement `create_sub_account(data: Dict) -> SubAccount`
  - Implement `update_sub_account(sub_id: str, data: Dict) -> None`
  - Implement `delete_sub_account(sub_id: str) -> None`

- [ ] T060 Implement ConfigController in src/controllers/config_controller.py
  - Extend BaseController
  - Inject APIService and StorageService
  - Implement `get_software_configs() -> List[SoftwareConfig]`
  - Implement `create_config(config: SoftwareConfig) -> None`
  - Implement `update_config(config_id: str, config: SoftwareConfig) -> None`
  - Implement `delete_config(config_id: str) -> None`
  - Implement `get_app_settings() -> AppSettings`
  - Implement `save_app_settings(settings: AppSettings) -> None`

- [ ] T061 Implement DownloadController in src/controllers/download_controller.py
  - Extend BaseController
  - Inject DownloadService and StorageService
  - Implement `get_downloads(filters: Dict) -> List[Download]`
  - Implement `start_download(download_id: str) -> None`
  - Start DownloadWorker thread
  - Implement `pause_download(download_id: str) -> None`
  - Implement `resume_download(download_id: str) -> None`
  - Handle download progress updates via signals

## Phase 3.10: View-Controller Integration

- [ ] T062 Connect LoginScreen to AuthController
  - Wire login_requested signal to AuthController.login()
  - Handle login success (navigate to main window)
  - Handle login failure (show error message)
  - Implement verification code request flow

- [ ] T063 Connect RenderJobsScreen to JobController
  - Load jobs on view initialization
  - Wire table row clicks to show detail dialog
  - Wire context menu actions to JobController methods
  - Implement real-time job polling (QTimer every 3 seconds)
  - Update table when job status changes
  - Handle search/filter changes

- [ ] T064 Connect MyDownloadsScreen to DownloadController
  - Load downloads on view initialization
  - Wire download button clicks to DownloadController.start_download()
  - Update progress bars with download progress signals
  - Handle download completion
  - Implement auto-download if enabled in settings

- [ ] T065 Connect AccountScreen to AccountController
  - Load user profile on view initialization
  - Wire profile edit save to AccountController.update_profile()
  - Load transaction history for balance tab
  - Wire sub-account CRUD operations to AccountController
  - Handle avatar upload

- [ ] T066 Connect SettingsScreen to ConfigController
  - Load app settings on view initialization
  - Wire settings changes to ConfigController.save_app_settings()
  - Implement settings validation before saving
  - Show success/error messages

- [ ] T067 Connect SoftwareConfigScreen to ConfigController
  - Load software configs on view initialization
  - Wire add config button to AddConfigDialog
  - Wire config save to ConfigController.create_config()
  - Wire config delete to ConfigController.delete_config()
  - Handle environment auto-detection

- [ ] T068 Register all routes in src/router/routes.py
  - Import all screen classes
  - Call router.register() for each route-view mapping
  - Routes: /login, /jobs, /analysis, /uploads, /downloads, /account, /settings, /settings/software-config
  - Add nested route support for dialogs

- [ ] T069 Implement main application entry point in src/main.py
  - Create QApplication instance
  - Load and apply QSS from resources
  - Initialize Router
  - Register all routes
  - Check auto-login (via AuthController)
  - Show LoginScreen or MainWindow based on auth state
  - Handle system tray icon if enabled
  - Set up application icon
  - Start event loop

## Phase 3.11: Testing - Unit Tests

- [ ] T070 [P] Write unit tests for all models in tests/unit/test_models.py
  - Test User validation (phone pattern, nickname length, balance >= 0)
  - Test RenderJob status transitions
  - Test RenderJob validation (progress, frames, cost)
  - Test all enum values
  - Test to_dict() and from_dict() serialization
  - Test change notification signals
  - Use pytest fixtures for sample data

- [ ] T071 [P] Write unit tests for validators in tests/unit/test_validators.py
  - Test phone validation with valid/invalid inputs
  - Test email validation
  - Test IP validation (IPv4 and IPv6)
  - Test path validation
  - Test version validation

- [ ] T072 [P] Write unit tests for formatters in tests/unit/test_formatters.py
  - Test file size formatting (bytes, KB, MB, GB)
  - Test duration formatting (seconds to HH:MM:SS)
  - Test currency formatting (CNY with decimals)
  - Test phone masking (138****1234)

- [ ] T073 [P] Write unit tests for StorageService in tests/unit/test_storage.py
  - Mock SQLite database with in-memory DB
  - Test save and retrieve jobs
  - Test config save and retrieve
  - Test app settings persistence

## Phase 3.12: Testing - Integration Tests

- [ ] T074 Write integration test for User Scenario 1 (Login Flow) in tests/integration/test_login_flow.py
  - Use pytest-qt and qtbot fixture
  - Mock API service
  - Create LoginScreen
  - Simulate phone input
  - Simulate code input
  - Click login button
  - Assert navigation to main window
  - Assert auth token saved

- [ ] T075 Write integration test for User Scenario 2 (View Render Jobs) in tests/integration/test_view_jobs.py
  - Mock JobService with sample jobs
  - Create RenderJobsScreen
  - Assert table populated with jobs
  - Simulate status filter selection
  - Assert filtered results
  - Simulate search input
  - Assert search results

- [ ] T076 Write integration test for User Scenario 3 (Submit Job) in tests/integration/test_submit_job.py
  - Mock JobService and UploadService
  - Create job submission flow (from mind map: AI云渲染 section)
  - Simulate file selection
  - Assert environment auto-detection
  - Assert missing assets detection
  - Simulate job submission
  - Assert upload progress updates
  - Assert job appears in list

- [ ] T077 Write integration test for User Scenario 4 (Monitor Progress) in tests/integration/test_monitor_progress.py
  - Mock real-time job updates
  - Create RenderJobsScreen with rendering job
  - Assert progress bar updates
  - Assert cost updates
  - Click job to open detail dialog
  - Assert logs displayed
  - Test pause/resume operations

- [ ] T078 Write integration test for User Scenario 5 (Download Renders) in tests/integration/test_downloads.py
  - Mock DownloadService
  - Create MyDownloadsScreen
  - Assert download list populated
  - Click download button
  - Assert download progress updates
  - Assert file saved to download path

- [ ] T079 Write integration test for User Scenario 6 (Configure Software) in tests/integration/test_software_config.py
  - Mock ConfigService
  - Create SoftwareConfigScreen
  - Click add config button
  - Fill AddConfigDialog form
  - Submit config
  - Assert config appears in list
  - Test delete config

- [ ] T080 Write integration test for User Scenario 7 (Manage Account) in tests/integration/test_account_management.py
  - Mock AccountService
  - Create AccountScreen
  - Test profile edit
  - Test transaction history load
  - Test sub-account creation
  - Test sub-account freeze/unfreeze

- [ ] T081 Write integration test for User Scenario 8 (Customer Service) in tests/integration/test_customer_service.py
  - Mock chat service
  - Open customer service widget
  - Simulate message send
  - Assert AI response
  - Test escalation to human after 3 unresolved queries

- [ ] T082 Write end-to-end integration test (Complete Workflow) in tests/integration/test_complete_workflow.py
  - Test full flow from quickstart.md: Login → Submit Job → Monitor → Download
  - Mock all external services
  - Assert data persists across screens
  - Assert no memory leaks (check QObject parent-child cleanup)

## Phase 3.13: Visual Verification & Polish

- [ ] T083 Visual verification against screenshot: Login Screen
  - Compare rendered LoginScreen against screen_shoot/login.png (if exists)
  - Verify colors match exactly (background #1a1a1a, primary button #00d4aa)
  - Verify spacing and padding
  - Verify font sizes and weights
  - Document any discrepancies

- [ ] T084 Visual verification against screenshot: Render Jobs Screen
  - Compare against screen_shoot/渲染作业.png
  - Verify table layout matches exactly
  - Verify status badge colors
  - Verify progress bar styling
  - Verify header and search bar
  - Document any discrepancies

- [ ] T085 Visual verification against screenshot: Downloads Screen
  - Compare against screen_shoot/我的下载.png
  - Verify empty state display
  - Verify table columns and styling
  - Document any discrepancies

- [ ] T086 Visual verification against screenshot: Settings - Software Config
  - Compare against screen_shoot/设置-软件插件配置.png
  - Verify config card layout
  - Verify sidebar styling
  - Verify add config button placement
  - Document any discrepancies

- [ ] T087 Visual verification against screenshot: Settings - Add Config Dialog
  - Compare against screen_shoot/设置-软件插件配置-添加配置.png
  - Verify modal styling
  - Verify form layout
  - Document any discrepancies

- [ ] T088 QSS refinement for pixel-perfect matching
  - Adjust colors in resources/styles/main.qss to match screenshots exactly
  - Adjust spacing, padding, margins
  - Adjust border radius for buttons and cards
  - Adjust shadow effects
  - Test on all 11 screens

- [ ] T089 Implement accessibility improvements
  - Add keyboard navigation support (Tab order)
  - Add keyboard shortcuts (Ctrl+F for search, etc.)
  - Add focus indicators (visible focus ring)
  - Add ARIA-like roles for screen readers (limited in Qt)
  - Test with keyboard-only navigation

- [ ] T090 Implement error handling edge cases
  - Handle network timeout gracefully (show retry option)
  - Handle API errors with user-friendly messages
  - Handle file not found errors during upload
  - Handle disk full during download
  - Handle corrupted local database (reinitialize)
  - Add global error handler in main.py

## Phase 3.14: Performance & Cross-Platform Testing

- [ ] T091 Performance testing with large datasets
  - Generate 1000 mock render jobs
  - Load into RenderJobsScreen
  - Measure table rendering time (must be < 500ms)
  - Test scroll performance (must be 60fps)
  - Test search performance (must be < 200ms)
  - Profile memory usage (must be < 500MB with active uploads)

- [ ] T092 Test real-time updates performance
  - Simulate 100 jobs updating simultaneously
  - Measure UI update latency (must be < 100ms)
  - Ensure no UI freezing during updates
  - Test with polling interval of 3 seconds

- [ ] T093 Cross-platform testing on Windows
  - Run full test suite on Windows 10+
  - Test file path handling (backslashes)
  - Test environment detection (registry access)
  - Verify QSS rendering consistency
  - Test system tray integration

- [ ] T094 Cross-platform testing on macOS
  - Run full test suite on macOS 11+
  - Test file path handling
  - Test environment detection (/Applications scanning)
  - Verify QSS rendering consistency
  - Test system tray integration (menu bar)

- [ ] T095 Cross-platform testing on Linux
  - Run full test suite on Ubuntu 22.04+
  - Test file path handling
  - Test environment detection (/usr/bin, /opt scanning)
  - Verify QSS rendering consistency
  - Test system tray integration

## Phase 3.15: Documentation & Finalization

- [ ] T096 [P] Write developer README.md in repository root
  - Installation instructions using uv
  - Running the application
  - Running tests
  - Building for distribution
  - Architecture overview (MVC, Router, Components)
  - Contributing guidelines
  - Link to constitution

- [ ] T097 [P] Write user documentation in docs/user-guide.md
  - Getting started
  - Login instructions
  - Submitting render jobs
  - Monitoring progress
  - Downloading renders
  - Managing account and settings
  - Screenshots for each section

- [ ] T098 [P] Generate API documentation
  - Use docstrings to generate HTML docs
  - Document all public APIs (models, controllers, services, components)
  - Include code examples
  - Host in docs/api/

- [ ] T099 Final constitution compliance review
  - Review all code against 7 constitutional principles
  - Verify MVC separation (no business logic in views, no UI in models)
  - Verify all navigation uses Router
  - Verify all components are reusable
  - Verify base class usage
  - Verify PyQt best practices (threading, memory management)
  - Verify screenshot fidelity
  - Document any deviations with justification

- [ ] T100 Create distribution package
  - Configure pyproject.toml for package build
  - Include resources in package data
  - Create launcher scripts for each platform
  - Test installation from package
  - Create release notes

---

## Dependencies Summary

**Critical Path**:
```
T001-T005 (Setup) → T006-T010 (Base Classes) → T011-T021 (Models) → T022-T028 (Services) →
T043 (LoginScreen) + T044 (MainWindow) → T045-T051 (Other Screens) → T057-T061 (Controllers) →
T062-T069 (Integration) → T070-T082 (Tests) → T083-T090 (Visual Polish) → T091-T095 (Performance) →
T096-T100 (Documentation)
```

**Parallel Opportunities**:
- T001-T005: All setup tasks can run in parallel
- T011-T021: All model implementations can run in parallel (after T006)
- T022-T028: All service implementations can run in parallel
- T029-T032: All utility implementations can run in parallel
- T033-T042: All component implementations can run in parallel (after T007)
- T052-T056: Dialog implementations can run in parallel (after T042)
- T070-T073: Unit tests can run in parallel
- T074-T082: Integration tests can run in parallel (after implementation complete)
- T083-T087: Visual verifications can run in parallel
- T093-T095: Cross-platform tests can run in parallel
- T096-T098: Documentation can run in parallel

## Parallel Execution Examples

### Example 1: Launch all model tasks together
```bash
# After T006 (BaseModel) is complete, run all model tasks in parallel:
Task: "Implement User model in src/models/user.py with fields from data-model.md"
Task: "Implement SubAccount model in src/models/user.py with permissions"
Task: "Implement Device model in src/models/user.py with IP validation"
Task: "Implement RenderJob model in src/models/render_job.py with status transitions"
Task: "Implement Asset model in src/models/render_job.py with upload tracking"
```

### Example 2: Launch all component tasks together
```bash
# After T007 (BaseView) is complete, run all component tasks in parallel:
Task: "Implement DataTable component in src/views/components/data_table.py"
Task: "Implement SearchBar component in src/views/components/search_bar.py"
Task: "Implement Dropdown component in src/views/components/dropdown.py"
Task: "Implement ProgressBar component in src/views/components/progress_bar.py"
Task: "Implement StatusBadge component in src/views/components/status_badge.py"
Task: "Implement Card component in src/views/components/card.py"
Task: "Implement Sidebar component in src/views/components/sidebar.py"
Task: "Implement Header component in src/views/components/header.py"
Task: "Implement Pagination component in src/views/components/pagination.py"
Task: "Implement Modal base in src/views/components/modal.py"
```

### Example 3: Launch all service tasks together
```bash
# All services can run in parallel:
Task: "Implement APIService base in src/services/api_service.py"
Task: "Implement AuthService in src/services/api_service.py"
Task: "Implement JobService in src/services/api_service.py"
Task: "Implement StorageService in src/services/storage_service.py"
Task: "Implement UploadService in src/services/upload_service.py"
Task: "Implement DownloadService in src/services/download_service.py"
Task: "Implement EnvironmentDetector in src/services/env_detector.py"
```

---

## Notes

- **[P] marker**: Tasks marked [P] can be executed in parallel with other [P] tasks in the same phase
- **File paths**: All paths are absolute from repository root `/Users/luzhipeng/projects/modal_maya/maya_pyqt/`
- **Testing**: Follow TDD - write tests before implementation where marked
- **QSS**: Apply styling from `resources/styles/` to all components and screens
- **Signals/Slots**: Use typed signals for all inter-component communication
- **Threading**: Use QThread for all background operations (upload, download, API calls)
- **Constitution**: Every task must comply with the 7 constitutional principles

## Validation Checklist

Before marking the feature complete:
- [ ] All 100 tasks completed
- [ ] All unit tests pass (pytest tests/unit/ -v)
- [ ] All integration tests pass (pytest tests/integration/ -v)
- [ ] Visual verification complete for all 11 screenshots
- [ ] Performance benchmarks met
- [ ] Cross-platform tests pass (Windows, macOS, Linux)
- [ ] Mind map features complete (all 70 functional requirements)
- [ ] Constitution compliance verified
- [ ] Documentation complete (user + developer)
- [ ] Package builds successfully

---

**Total Tasks**: 100
**Parallelizable Tasks**: 42 (marked with [P])
**Estimated Duration**: 8-10 weeks with team of 3-4 developers
**Next Command**: Begin with Phase 3.1 (T001-T005) setup tasks
