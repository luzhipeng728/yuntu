# Feature Specification: Cloud Rendering Desktop Client

**Feature Branch**: `001-pyqt-uv-pyqt`
**Created**: 2025-10-04
**Status**: Draft
**Input**: User description: "使用pyqt，使用uv管理整个环境，使用pyqt的方式，通过我们的my.mm文件中的脑图说明，要完整复刻整个screen_shoot里面所有的界面，能够实现所有点击跳转逻辑，和所有界面显示效果，并且要是一个mvc的架构，通过继承和基类的方式，方便后续添加pyqt的路由界面，和界面的开发，有组件的概念，能够更加方便开发"

## User Scenarios & Testing

### Primary User Story
As a 3D artist or rendering professional, I need a desktop application to submit rendering jobs to the cloud, monitor their progress in real-time, manage my account settings, and download completed renders, so that I can efficiently outsource computationally intensive rendering tasks without managing local infrastructure.

### Acceptance Scenarios

1. **Given** the user has not logged in, **When** they launch the application, **Then** they see a login screen with options for phone verification code login or WeChat QR code login

2. **Given** the user is logged in, **When** they navigate to the "渲染作业" (Render Jobs) tab, **Then** they see a list of all their rendering jobs with status, progress, and job details

3. **Given** the user has a rendering job in progress, **When** they click on the job, **Then** they can view detailed progress including first frame preview, time elapsed, cost estimate, and real-time logs

4. **Given** the user wants to submit a new render, **When** they prepare their scene file, **Then** the system automatically detects their local software environment (Maya/Max/Blender versions and plugins) and scans for required assets

5. **Given** the user has completed renders, **When** they navigate to "我的下载" (My Downloads), **Then** they can view, filter, and download their rendered frames or sequences

6. **Given** the user needs to configure software settings, **When** they navigate to Settings → Software Plugin Configuration, **Then** they can add, edit, or remove software and plugin configurations for different rendering environments

7. **Given** the user wants to manage their account, **When** they access "我的账号" (My Account), **Then** they can view/edit personal info, check balance, manage sub-accounts, and complete identity verification

8. **Given** the user encounters an issue, **When** they click the customer service button, **Then** they can chat with an AI assistant that escalates to human support if unresolved

### Edge Cases

- What happens when asset files are missing during job submission? → System must detect missing files, display a warning dialog with file paths, and block submission until resolved
- What happens when a render job fails mid-process? → System must mark job as failed, preserve error logs, show failure reason in UI, and allow user to resubmit
- What happens when user has insufficient balance for a job? → System must show balance warning, prevent job submission, and offer quick recharge option
- What happens when network disconnects during upload? → System must pause upload, show connection status, and resume when network recovers
- What happens when user tries to exceed sub-account permission limits? → System must validate against permission settings and show clear denial message
- What happens when downloading large render sequences? → System must show download progress, support pause/resume, and verify file integrity

## Requirements

### Functional Requirements

#### Authentication & Account Management (FR-001 to FR-015)

- **FR-001**: System MUST support phone number verification code login with optional 30-day auto-login
- **FR-002**: System MUST support WeChat QR code scanning login with phone verification requirement
- **FR-003**: System MUST allow first-time phone login to automatically register new accounts
- **FR-004**: Users MUST be able to view and edit personal profile (avatar, nickname, phone, WeChat ID)
- **FR-005**: Users MUST be able to view account balance and recharge online
- **FR-006**: Users MUST be able to query detailed cost history with filtering by date range
- **FR-007**: System MUST support sub-account creation, deletion, and freezing
- **FR-008**: Users MUST be able to view sub-account statistics (costs, tasks) and detailed activity
- **FR-009**: System MUST allow setting sub-account permissions (cost quota, task limits, sub-account creation rights)
- **FR-010**: System MUST support individual identity verification (ID card front/back photos)
- **FR-011**: System MUST support enterprise verification (business license + stamped commitment letter photos)
- **FR-012**: System MUST log all login activities (time, device, IP address)
- **FR-013**: System MUST send notifications for abnormal login attempts
- **FR-014**: Users MUST be able to view all currently logged-in devices
- **FR-015**: Users MUST be able to manually logout specific devices remotely

#### Rendering Job Management (FR-016 to FR-045)

- **FR-016**: System MUST automatically detect local production environment including software (3ds Max, Maya, Blender, C4D, UE) and their versions
- **FR-017**: System MUST automatically detect installed plugins (Arnold, Redshift, Yeti, etc.) and their versions
- **FR-018**: System MUST automatically scan local scene files and detect all associated assets
- **FR-019**: System MUST detect missing assets and display warning dialog with specific file paths
- **FR-020**: System MUST support batch asset upload via drag-and-drop or folder upload
- **FR-021**: System MUST allow users to set upload priority by reordering tasks in a list
- **FR-022**: System MUST display real-time progress for each rendering job including percentage complete, frames rendered, and time elapsed
- **FR-023**: System MUST generate and display first frame preview immediately after upload completion
- **FR-024**: System MUST estimate remaining time based on current rendering speed
- **FR-025**: System MUST provide total cost estimate and real-time cost tracking
- **FR-026**: System MUST display job status labels (queued, rendering, completed, failed, paused)
- **FR-027**: System MUST send popup notifications for progress updates, completion, and failures
- **FR-028**: System MUST provide real-time preview of completed frames with playback controls (frame-by-frame, speed adjustment)
- **FR-029**: System MUST display real-time rendering logs with auto-refresh capability
- **FR-030**: System MUST export rendering logs to file format
- **FR-031**: System MUST analyze and highlight error causes in failed jobs (material errors, missing plugins, etc.)
- **FR-032**: System MUST support task filtering (all, in-progress, completed, cancelled, failed)
- **FR-033**: System MUST support task search by job name, submission time, or job ID
- **FR-034**: System MUST support task sorting by submission time, completion time, cost, or progress
- **FR-035**: System MUST support custom task grouping (e.g., "Project A", "Test Jobs")
- **FR-036**: System MUST allow priority reordering via drag-and-drop in task list
- **FR-037**: System MUST support job control operations (pause, resume, terminate, resubmit)
- **FR-038**: System MUST allow parameter editing for queued jobs
- **FR-039**: System MUST allow supplementing missing assets for queued jobs
- **FR-040**: System MUST support task deletion with option to delete cloud data
- **FR-041**: System MUST export task list to Excel with parameters and cost information
- **FR-042**: System MUST display job details (name, times, status, cost, software/renderer versions, resolution, parameters)
- **FR-043**: System MUST display asset list with file names, sizes, and upload status
- **FR-044**: System MUST show detailed cost breakdown (time consumed, unit price, total cost)
- **FR-045**: System MUST support time range filtering (recent week, recent month, custom date range)

#### Rendering Environment Configuration (FR-046 to FR-055)

- **FR-046**: System MUST support custom plugin upload to cloud rendering environment
- **FR-047**: System MUST support plugin version matching for compatibility with software/renderer
- **FR-048**: System MUST allow selective plugin enable/disable per job
- **FR-049**: System MUST automatically match optimal software and renderer environment based on scene file
- **FR-050**: System MUST allow manual override of software version and renderer configuration
- **FR-051**: System MUST support saving environment configurations as reusable templates
- **FR-052**: System MUST allow setting software version (e.g., 3ds Max 2023, Maya 2024)
- **FR-053**: System MUST allow setting renderer and version (e.g., Redshift, V-Ray 6, Arnold 7)
- **FR-054**: System MUST support custom resolution settings or predefined common resolutions
- **FR-055**: System MUST support animation-specific parameters (frame range: start/end/step, per-frame timeout)

#### Additional Features (FR-056 to FR-070)

- **FR-056**: System MUST support setting per-job budget limit with auto-pause when exceeded
- **FR-057**: System MUST provide analysis list view for job analytics
- **FR-058**: System MUST provide "My Uploads" view showing upload history and status
- **FR-059**: System MUST provide "My Downloads" view with filtering by project, size, resource count, level, type, and time
- **FR-060**: System MUST support automatic download of completed renders when enabled
- **FR-061**: System MUST allow custom download file save path with default non-system drive location
- **FR-062**: System MUST support startup settings (launch on boot, auto-login on startup)
- **FR-063**: System MUST support system tray settings (minimize to tray, tray icon status display)
- **FR-064**: System MUST support cache management (path modification, size limit)
- **FR-065**: System MUST support notification settings (enable/disable notifications and sound effects)
- **FR-066**: System MUST provide usage tutorials and workflow guides in help center
- **FR-067**: System MUST provide FAQ section for common issues (missing assets, render failures, network errors)
- **FR-068**: System MUST support automatic version updates with manual update check option
- **FR-069**: System MUST provide AI customer service chat with multi-turn conversation and escalation to human support
- **FR-070**: System MUST provide feedback form for feature suggestions and bug reports with screenshot/attachment upload

### Key Entities

- **User**: Represents a registered user account with authentication credentials, personal profile (avatar, nickname, phone, WeChat ID), account balance, verification status (individual/enterprise), and login history
- **SubAccount**: Represents a child account under a main user with permission settings (cost quota, task submission limits, sub-account creation rights), usage statistics, and relationship to parent account
- **RenderJob**: Represents a cloud rendering task with job ID, scene name, software/plugin environment, status (queued/rendering/completed/failed/paused), progress metrics (frames completed, percentage, time elapsed), cost information, associated assets, and rendering parameters
- **Asset**: Represents a file required for rendering (scene files, textures, models) with file path, size, upload status, and association with render jobs
- **SoftwareConfig**: Represents a software and plugin configuration template with software name/version, renderer name/version, plugin list with versions, and custom settings
- **RenderLog**: Represents execution logs for a render job with timestamp, log messages, error indicators, and job reference
- **Download**: Represents a completed render output with project name, file size, resource count, classification (level/type), creation time, download status, and local save path
- **Notification**: Represents system notifications for job events (progress updates, completion, failures, security alerts) with notification type, message content, timestamp, and read status
- **Device**: Represents a logged-in session with device information, IP address, login time, and active status
- **Transaction**: Represents account financial activity (charges, rendering costs) with transaction type, amount, timestamp, and description

---

## Review & Acceptance Checklist

### Content Quality
- [x] No implementation details (languages, frameworks, APIs)
- [x] Focused on user value and business needs
- [x] Written for non-technical stakeholders
- [x] All mandatory sections completed

### Requirement Completeness
- [x] No [NEEDS CLARIFICATION] markers remain
- [x] Requirements are testable and unambiguous
- [x] Success criteria are measurable
- [x] Scope is clearly bounded
- [x] Dependencies and assumptions identified

---

## Execution Status

- [x] User description parsed
- [x] Key concepts extracted
- [x] Ambiguities marked
- [x] User scenarios defined
- [x] Requirements generated
- [x] Entities identified
- [x] Review checklist passed

---
