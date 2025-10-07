# Data Model: Cloud Rendering Desktop Client

**Feature**: 001-pyqt-uv-pyqt
**Date**: 2025-10-04

## Model Layer Architecture

All models inherit from `BaseModel` which provides:
- Data validation using dataclass validators
- Change notification via signals
- Serialization to/from dict/JSON
- Equality and hashing support

## Core Entities

### 1. User

Represents an authenticated user account.

**Fields**:
- `user_id: str` - Unique identifier (Primary key)
- `phone: str` - Phone number (masked display: 138****1234)
- `wechat_id: Optional[str]` - Linked WeChat ID
- `nickname: str` - Display name
- `avatar_url: Optional[str]` - Profile picture URL
- `balance: Decimal` - Account balance (CNY)
- `verification_status: VerificationStatus` - Enum: NONE, INDIVIDUAL, ENTERPRISE
- `verification_data: Optional[Dict]` - ID/license info for verified users
- `created_at: datetime`
- `last_login_at: datetime`

**Validation Rules**:
- `phone` must match pattern `1[3-9]\d{9}`
- `nickname` length 1-20 characters
- `balance` >= 0

**Relationships**:
- One-to-many with `SubAccount` (parent → children)
- One-to-many with `Device` (user → sessions)
- One-to-many with `Transaction` (user → transactions)

**State Transitions**:
```
NONE → INDIVIDUAL (submit ID verification)
NONE → ENTERPRISE (submit business license)
```

---

### 2. SubAccount

Represents a child account under a main user.

**Fields**:
- `sub_account_id: str` - Unique identifier
- `parent_user_id: str` - Foreign key to parent User
- `nickname: str`
- `phone: str`
- `avatar_url: Optional[str]`
- `permissions: SubAccountPermissions` - Nested object
- `status: AccountStatus` - Enum: ACTIVE, FROZEN
- `total_cost: Decimal` - Cumulative spending
- `total_tasks: int` - Cumulative job count
- `created_at: datetime`

**SubAccountPermissions** (nested):
- `cost_quota: Optional[Decimal]` - Maximum spending limit (None = unlimited)
- `task_quota: Optional[int]` - Maximum jobs per period (None = unlimited)
- `can_create_sub_accounts: bool` - Permission to create children

**Validation Rules**:
- `cost_quota` >= 0 if set
- `task_quota` > 0 if set
- Cannot exceed parent user's balance

**Relationships**:
- Many-to-one with `User` (child → parent)

---

### 3. Device

Represents a logged-in session/device.

**Fields**:
- `device_id: str` - Unique identifier
- `user_id: str` - Foreign key to User
- `device_name: str` - e.g., "Chrome on Windows"
- `ip_address: str` - Last known IP
- `login_at: datetime`
- `last_active_at: datetime`
- `is_current: bool` - True for this device's session

**Validation Rules**:
- `ip_address` must be valid IPv4/IPv6
- Only one device can be `is_current` per user at a time

---

### 4. RenderJob

Represents a cloud rendering task.

**Fields**:
- `job_id: str` - Unique identifier (server-assigned)
- `user_id: str` - Foreign key to User
- `scene_name: str` - Display name from file
- `software: str` - e.g., "Maya 2024"
- `renderer: str` - e.g., "Arnold 7.2.4"
- `status: JobStatus` - Enum: QUEUED, UPLOADING, RENDERING, PAUSED, COMPLETED, FAILED, CANCELLED
- `progress: int` - Percentage 0-100
- `frames_completed: int` - For animation jobs
- `frames_total: int` - For animation jobs
- `time_elapsed: timedelta` - Actual rendering time
- `time_remaining_estimate: Optional[timedelta]` - Based on current speed
- `cost: Decimal` - Current cost
- `cost_estimate: Optional[Decimal]` - Projected total cost
- `budget_limit: Optional[Decimal]` - Auto-pause threshold
- `submitted_at: datetime`
- `started_at: Optional[datetime]`
- `completed_at: Optional[datetime]`
- `config: RenderConfig` - Nested object
- `error_message: Optional[str]` - For failed jobs

**RenderConfig** (nested):
- `resolution: Tuple[int, int]` - (width, height)
- `frame_range: Optional[Tuple[int, int, int]]` - (start, end, step) for animation
- `frame_timeout: Optional[int]` - Max seconds per frame
- `plugins: List[str]` - Enabled plugin names
- `custom_params: Dict[str, Any]` - Renderer-specific settings

**Validation Rules**:
- `progress` must be 0-100
- `frames_completed` <= `frames_total`
- `cost` >= 0
- `budget_limit` > 0 if set
- `status` transitions follow defined flow

**Status Transitions**:
```
QUEUED → UPLOADING → RENDERING ⇄ PAUSED
                  ↘ COMPLETED
                  ↘ FAILED
                  ↘ CANCELLED
```

**Relationships**:
- Many-to-one with `User`
- One-to-many with `Asset` (job → assets)
- One-to-many with `RenderLog` (job → logs)
- One-to-many with `Download` (job → output files)

---

### 5. Asset

Represents a file required for rendering.

**Fields**:
- `asset_id: str`
- `job_id: str` - Foreign key to RenderJob
- `file_path: str` - Local path
- `file_name: str` - Base name
- `file_size: int` - Bytes
- `file_type: AssetType` - Enum: SCENE, TEXTURE, MODEL, CACHE, OTHER
- `upload_status: UploadStatus` - Enum: PENDING, UPLOADING, UPLOADED, FAILED
- `upload_progress: int` - Percentage 0-100
- `missing: bool` - True if file not found locally
- `uploaded_at: Optional[datetime]`

**Validation Rules**:
- `file_size` > 0
- `upload_progress` 0-100
- `file_path` must exist unless `missing` is True

**Relationships**:
- Many-to-one with `RenderJob`

---

### 6. RenderLog

Represents execution logs for a render job.

**Fields**:
- `log_id: int` - Auto-increment
- `job_id: str` - Foreign key to RenderJob
- `timestamp: datetime`
- `level: LogLevel` - Enum: DEBUG, INFO, WARNING, ERROR
- `message: str` - Log content
- `frame_number: Optional[int]` - For frame-specific logs

**Validation Rules**:
- `message` max length 5000 characters

**Relationships**:
- Many-to-one with `RenderJob`

---

### 7. SoftwareConfig

Represents a software and plugin configuration template.

**Fields**:
- `config_id: str`
- `user_id: str` - Owner
- `config_name: str` - User-defined name (e.g., "YTKJ_Ice", "wolf-test1")
- `software: str` - e.g., "Maya"
- `software_version: str` - e.g., "2025"
- `plugins: List[PluginInfo]` - Installed plugins

**PluginInfo** (nested):
- `plugin_name: str` - e.g., "mtoa", "redshift"
- `plugin_version: str` - e.g., "5.5.4", "2025.6.0"

**Validation Rules**:
- `config_name` unique per user
- `software_version` must be valid version string
- At least one plugin required

**Relationships**:
- Many-to-one with `User` (config → owner)

---

### 8. Download

Represents a completed render output available for download.

**Fields**:
- `download_id: str`
- `job_id: str` - Foreign key to RenderJob
- `project_name: str` - User-defined or from job
- `resource_size: int` - Total bytes
- `resource_count: int` - Number of files
- `level: Optional[str]` - Classification (from mind map)
- `file_type: str` - e.g., "EXR", "PNG", "MP4"
- `created_at: datetime` - When render completed
- `download_status: DownloadStatus` - Enum: AVAILABLE, DOWNLOADING, DOWNLOADED, FAILED
- `download_progress: int` - Percentage 0-100
- `local_path: Optional[str]` - Where downloaded
- `downloaded_at: Optional[datetime]`

**Validation Rules**:
- `resource_size` > 0
- `resource_count` > 0
- `download_progress` 0-100

**Relationships**:
- Many-to-one with `RenderJob`

---

### 9. Notification

Represents system notifications for job events.

**Fields**:
- `notification_id: str`
- `user_id: str` - Recipient
- `notification_type: NotificationType` - Enum: JOB_PROGRESS, JOB_COMPLETE, JOB_FAILED, SECURITY_ALERT, ACCOUNT_UPDATE
- `title: str`
- `message: str`
- `related_job_id: Optional[str]` - For job notifications
- `created_at: datetime`
- `read_at: Optional[datetime]`
- `is_read: bool`

**Validation Rules**:
- `title` max 100 characters
- `message` max 500 characters

**Relationships**:
- Many-to-one with `User`
- Many-to-one with `RenderJob` (optional)

---

### 10. Transaction

Represents account financial activity.

**Fields**:
- `transaction_id: str`
- `user_id: str` - Foreign key to User
- `transaction_type: TransactionType` - Enum: CHARGE, RENDER_COST, REFUND
- `amount: Decimal` - Positive for charges, negative for costs
- `balance_before: Decimal`
- `balance_after: Decimal`
- `description: str` - Human-readable description
- `related_job_id: Optional[str]` - For render costs
- `created_at: datetime`

**Validation Rules**:
- `amount` != 0
- `balance_after` = `balance_before` + `amount`

**Relationships**:
- Many-to-one with `User`
- Many-to-one with `RenderJob` (optional)

---

### 11. AppSettings

Local application settings (not synced to cloud).

**Fields**:
- `auto_login: bool` - Default: False
- `start_on_boot: bool` - Default: False
- `minimize_to_tray: bool` - Default: True
- `tray_show_status: bool` - Default: True
- `notification_enabled: bool` - Default: True
- `notification_sound: bool` - Default: True
- `auto_download: bool` - Default: True
- `download_path: str` - Default: platform-specific
- `cache_path: str` - Default: platform-specific
- `cache_size_limit_mb: int` - Default: 5000 (5GB)
- `theme: str` - Default: "dark" (currently only option)
- `language: str` - Default: "zh_CN"

**Validation Rules**:
- `download_path` must be writable directory
- `cache_size_limit_mb` > 100 (minimum 100MB)

---

## Enums

### VerificationStatus
- `NONE` - Not verified
- `INDIVIDUAL` - Personal ID verified
- `ENTERPRISE` - Business license verified

### AccountStatus
- `ACTIVE` - Normal operation
- `FROZEN` - Temporarily disabled

### JobStatus
- `QUEUED` - Waiting to start
- `UPLOADING` - Uploading assets
- `RENDERING` - Currently rendering
- `PAUSED` - Temporarily stopped
- `COMPLETED` - Successfully finished
- `FAILED` - Error occurred
- `CANCELLED` - User cancelled

### AssetType
- `SCENE` - Main scene file (.ma, .max, .blend)
- `TEXTURE` - Image files
- `MODEL` - 3D models
- `CACHE` - Simulation caches
- `OTHER` - Other dependencies

### UploadStatus
- `PENDING` - Not started
- `UPLOADING` - In progress
- `UPLOADED` - Complete
- `FAILED` - Upload error

### DownloadStatus
- `AVAILABLE` - Ready to download
- `DOWNLOADING` - In progress
- `DOWNLOADED` - Complete
- `FAILED` - Download error

### LogLevel
- `DEBUG`
- `INFO`
- `WARNING`
- `ERROR`

### NotificationType
- `JOB_PROGRESS` - Progress update
- `JOB_COMPLETE` - Job finished
- `JOB_FAILED` - Job error
- `SECURITY_ALERT` - Unusual activity
- `ACCOUNT_UPDATE` - Account changes

### TransactionType
- `CHARGE` - Money added
- `RENDER_COST` - Job expense
- `REFUND` - Money returned

---

## Model Implementation Example

```python
from dataclasses import dataclass, field
from datetime import datetime
from decimal import Decimal
from enum import Enum
from typing import Optional, List, Dict, Any
from PyQt6.QtCore import QObject, pyqtSignal

class JobStatus(Enum):
    QUEUED = "queued"
    UPLOADING = "uploading"
    RENDERING = "rendering"
    PAUSED = "paused"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"

@dataclass
class RenderConfig:
    resolution: tuple[int, int]
    frame_range: Optional[tuple[int, int, int]] = None
    frame_timeout: Optional[int] = None
    plugins: List[str] = field(default_factory=list)
    custom_params: Dict[str, Any] = field(default_factory=dict)

class BaseModel(QObject):
    """Base class for all models with change notification"""
    changed = pyqtSignal()

    def __init__(self):
        super().__init__()

    def notify_change(self):
        """Emit change signal for observers"""
        self.changed.emit()

@dataclass
class RenderJob(BaseModel):
    job_id: str
    user_id: str
    scene_name: str
    software: str
    renderer: str
    status: JobStatus
    progress: int = 0
    frames_completed: int = 0
    frames_total: int = 0
    time_elapsed: timedelta = field(default_factory=timedelta)
    time_remaining_estimate: Optional[timedelta] = None
    cost: Decimal = Decimal("0")
    cost_estimate: Optional[Decimal] = None
    budget_limit: Optional[Decimal] = None
    submitted_at: datetime = field(default_factory=datetime.now)
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    config: RenderConfig = field(default_factory=RenderConfig)
    error_message: Optional[str] = None

    def __post_init__(self):
        BaseModel.__init__(self)

    def validate(self) -> List[str]:
        """Return list of validation errors"""
        errors = []

        if not 0 <= self.progress <= 100:
            errors.append("Progress must be 0-100")

        if self.frames_completed > self.frames_total:
            errors.append("Frames completed cannot exceed total")

        if self.cost < 0:
            errors.append("Cost cannot be negative")

        if self.budget_limit is not None and self.budget_limit <= 0:
            errors.append("Budget limit must be positive")

        return errors

    def is_valid(self) -> bool:
        """Check if model is valid"""
        return len(self.validate()) == 0

    def can_transition_to(self, new_status: JobStatus) -> bool:
        """Check if status transition is allowed"""
        allowed_transitions = {
            JobStatus.QUEUED: [JobStatus.UPLOADING, JobStatus.CANCELLED],
            JobStatus.UPLOADING: [JobStatus.RENDERING, JobStatus.FAILED, JobStatus.CANCELLED],
            JobStatus.RENDERING: [JobStatus.PAUSED, JobStatus.COMPLETED, JobStatus.FAILED, JobStatus.CANCELLED],
            JobStatus.PAUSED: [JobStatus.RENDERING, JobStatus.CANCELLED],
            JobStatus.COMPLETED: [],
            JobStatus.FAILED: [],
            JobStatus.CANCELLED: [],
        }

        return new_status in allowed_transitions.get(self.status, [])

    def update_status(self, new_status: JobStatus):
        """Update status with validation"""
        if not self.can_transition_to(new_status):
            raise ValueError(f"Cannot transition from {self.status} to {new_status}")

        self.status = new_status
        self.notify_change()

    def to_dict(self) -> Dict[str, Any]:
        """Serialize to dictionary"""
        return {
            'job_id': self.job_id,
            'user_id': self.user_id,
            'scene_name': self.scene_name,
            'software': self.software,
            'renderer': self.renderer,
            'status': self.status.value,
            'progress': self.progress,
            # ... other fields
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'RenderJob':
        """Deserialize from dictionary"""
        return cls(
            job_id=data['job_id'],
            user_id=data['user_id'],
            scene_name=data['scene_name'],
            software=data['software'],
            renderer=data['renderer'],
            status=JobStatus(data['status']),
            progress=data.get('progress', 0),
            # ... other fields
        )
```

---

## Database Schema (SQLite for local storage)

```sql
-- Local job cache for offline viewing
CREATE TABLE render_jobs (
    job_id TEXT PRIMARY KEY,
    user_id TEXT NOT NULL,
    scene_name TEXT NOT NULL,
    software TEXT,
    renderer TEXT,
    status TEXT,
    progress INTEGER DEFAULT 0,
    frames_completed INTEGER DEFAULT 0,
    frames_total INTEGER DEFAULT 0,
    cost TEXT,  -- Stored as string for Decimal precision
    submitted_at TEXT,
    completed_at TEXT,
    config_json TEXT,  -- RenderConfig as JSON
    error_message TEXT,
    sync_status TEXT DEFAULT 'synced'  -- 'synced', 'pending', 'conflict'
);

CREATE INDEX idx_jobs_user ON render_jobs(user_id);
CREATE INDEX idx_jobs_status ON render_jobs(status);
CREATE INDEX idx_jobs_submitted ON render_jobs(submitted_at DESC);

CREATE TABLE assets (
    asset_id TEXT PRIMARY KEY,
    job_id TEXT,
    file_path TEXT,
    file_name TEXT,
    file_size INTEGER,
    file_type TEXT,
    upload_status TEXT,
    upload_progress INTEGER DEFAULT 0,
    missing INTEGER DEFAULT 0,
    FOREIGN KEY (job_id) REFERENCES render_jobs(job_id) ON DELETE CASCADE
);

CREATE INDEX idx_assets_job ON assets(job_id);

CREATE TABLE render_logs (
    log_id INTEGER PRIMARY KEY AUTOINCREMENT,
    job_id TEXT,
    timestamp TEXT,
    level TEXT,
    message TEXT,
    frame_number INTEGER,
    FOREIGN KEY (job_id) REFERENCES render_jobs(job_id) ON DELETE CASCADE
);

CREATE INDEX idx_logs_job ON render_logs(job_id);
CREATE INDEX idx_logs_timestamp ON render_logs(timestamp DESC);

CREATE TABLE software_configs (
    config_id TEXT PRIMARY KEY,
    user_id TEXT,
    config_name TEXT,
    software TEXT,
    software_version TEXT,
    plugins_json TEXT,  -- List[PluginInfo] as JSON
    created_at TEXT
);

CREATE INDEX idx_configs_user ON software_configs(user_id);
```

---

## Validation Summary

All models include:
- Field type validation via Python type hints
- Business rule validation via `validate()` methods
- State transition validation for status fields
- Relationships enforced via foreign keys
- Change notification via Qt signals for UI updates

This data model fully supports all 70 functional requirements from the specification.
