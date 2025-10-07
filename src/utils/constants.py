"""Application constants and configuration values."""

from enum import Enum


class AppConstants:
    """Application-wide constants."""

    # Application info
    APP_NAME = "盛世云图渲染客户端"
    APP_VERSION = "1.0.0"
    APP_AUTHOR = "盛世云图"

    # API configuration
    API_BASE_URL = "https://api.example.com/v1"
    API_TIMEOUT = 30  # seconds
    API_RETRY_ATTEMPTS = 3

    # File size limits
    MAX_FILE_SIZE = 10 * 1024 * 1024 * 1024  # 10 GB
    MAX_SCENE_SIZE = 5 * 1024 * 1024 * 1024  # 5 GB
    MAX_TEXTURE_SIZE = 500 * 1024 * 1024  # 500 MB

    # Upload/Download
    CHUNK_SIZE = 1024 * 1024  # 1 MB
    MAX_CONCURRENT_UPLOADS = 5
    MAX_CONCURRENT_DOWNLOADS = 5

    # Job limits
    MAX_FRAME_COUNT = 10000
    MAX_RESOLUTION_WIDTH = 16384
    MAX_RESOLUTION_HEIGHT = 16384
    DEFAULT_FRAME_TIMEOUT = 3600  # 1 hour per frame

    # UI constants
    TABLE_PAGE_SIZE = 20
    LOG_PAGE_SIZE = 100
    NOTIFICATION_DISPLAY_TIME = 5000  # milliseconds

    # Session
    TOKEN_REFRESH_INTERVAL = 3600  # 1 hour
    SESSION_TIMEOUT = 7200  # 2 hours
    MAX_LOGIN_DEVICES = 5

    # Validation
    NICKNAME_MIN_LENGTH = 1
    NICKNAME_MAX_LENGTH = 20
    PASSWORD_MIN_LENGTH = 8
    PASSWORD_MAX_LENGTH = 32

    # File extensions
    SCENE_EXTENSIONS = {
        "maya": [".ma", ".mb"],
        "3dsmax": [".max"],
        "blender": [".blend"],
        "cinema4d": [".c4d"],
        "unreal": [".uproject", ".umap"],
    }

    TEXTURE_EXTENSIONS = [
        ".jpg",
        ".jpeg",
        ".png",
        ".tga",
        ".tif",
        ".tiff",
        ".exr",
        ".hdr",
    ]

    # Cache settings
    CACHE_EXPIRY_TIME = 300  # 5 minutes
    MAX_CACHE_SIZE = 100 * 1024 * 1024  # 100 MB


class StatusColors:
    """Status indicator colors."""

    # Job status colors
    QUEUED = "#808080"  # Gray
    UPLOADING = "#3498db"  # Blue
    RENDERING = "#00d4aa"  # Teal (primary)
    PAUSED = "#f39c12"  # Orange
    COMPLETED = "#27ae60"  # Green
    FAILED = "#e74c3c"  # Red
    CANCELLED = "#95a5a6"  # Light gray

    # Upload/Download status colors
    PENDING = "#bdc3c7"  # Light gray
    IN_PROGRESS = "#3498db"  # Blue
    SUCCESS = "#27ae60"  # Green
    ERROR = "#e74c3c"  # Red


class UIStrings:
    """UI text strings and messages."""

    # Common actions
    CONFIRM = "确认"
    CANCEL = "取消"
    SAVE = "保存"
    DELETE = "删除"
    EDIT = "编辑"
    ADD = "添加"
    REMOVE = "移除"
    REFRESH = "刷新"
    SEARCH = "搜索"
    FILTER = "筛选"
    EXPORT = "导出"
    IMPORT = "导入"

    # Login
    LOGIN_TITLE = "登录"
    LOGIN_WITH_PHONE = "手机号登录"
    LOGIN_WITH_WECHAT = "微信登录"
    SEND_CODE = "发送验证码"
    ENTER_CODE = "请输入验证码"
    AUTO_LOGIN = "自动登录"
    REMEMBER_PASSWORD = "记住密码"

    # Job management
    CREATE_JOB = "创建任务"
    JOB_LIST = "任务列表"
    JOB_DETAILS = "任务详情"
    PAUSE_JOB = "暂停任务"
    RESUME_JOB = "恢复任务"
    CANCEL_JOB = "取消任务"
    DELETE_JOB = "删除任务"

    # Upload/Download
    UPLOAD_FILES = "上传文件"
    DOWNLOAD_FILES = "下载文件"
    UPLOAD_PROGRESS = "上传进度"
    DOWNLOAD_PROGRESS = "下载进度"
    PAUSE_UPLOAD = "暂停上传"
    RESUME_UPLOAD = "恢复上传"
    CANCEL_UPLOAD = "取消上传"

    # Settings
    SETTINGS = "设置"
    SOFTWARE_CONFIG = "软件配置"
    ACCOUNT_SETTINGS = "账号设置"
    GENERAL_SETTINGS = "通用设置"
    ABOUT = "关于"

    # Messages
    SUCCESS_MESSAGE = "操作成功"
    ERROR_MESSAGE = "操作失败"
    CONFIRM_DELETE = "确认删除吗？"
    CONFIRM_CANCEL = "确认取消吗？"
    NO_DATA = "暂无数据"
    LOADING = "加载中..."
    NETWORK_ERROR = "网络错误，请检查网络连接"

    # Validation messages
    PHONE_INVALID = "手机号格式不正确"
    CODE_INVALID = "验证码格式不正确"
    NICKNAME_INVALID = "昵称格式不正确"
    FILE_NOT_FOUND = "文件不存在"
    FILE_TOO_LARGE = "文件过大"


class NavigationPaths:
    """Navigation route paths."""

    LOGIN = "/login"
    MAIN = "/main"
    RENDER_JOBS = "/jobs"
    JOB_DETAILS = "/jobs/:id"
    ANALYSIS = "/analysis"
    MY_UPLOADS = "/uploads"
    MY_DOWNLOADS = "/downloads"
    ACCOUNT = "/account"
    SETTINGS = "/settings"
    SOFTWARE_CONFIG = "/settings/software-config"


class EventTypes(Enum):
    """Application event types."""

    # Auth events
    LOGIN_SUCCESS = "login_success"
    LOGOUT = "logout"
    TOKEN_EXPIRED = "token_expired"

    # Job events
    JOB_CREATED = "job_created"
    JOB_UPDATED = "job_updated"
    JOB_DELETED = "job_deleted"
    JOB_STATUS_CHANGED = "job_status_changed"

    # Upload events
    UPLOAD_STARTED = "upload_started"
    UPLOAD_PROGRESS = "upload_progress"
    UPLOAD_COMPLETED = "upload_completed"
    UPLOAD_FAILED = "upload_failed"

    # Download events
    DOWNLOAD_STARTED = "download_started"
    DOWNLOAD_PROGRESS = "download_progress"
    DOWNLOAD_COMPLETED = "download_completed"
    DOWNLOAD_FAILED = "download_failed"

    # UI events
    THEME_CHANGED = "theme_changed"
    LANGUAGE_CHANGED = "language_changed"
    NOTIFICATION_RECEIVED = "notification_received"


class LogLevels:
    """Logging levels."""

    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"
