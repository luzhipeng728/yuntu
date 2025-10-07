
# Implementation Plan: Cloud Rendering Desktop Client

**Branch**: `001-pyqt-uv-pyqt` | **Date**: 2025-10-04 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/Users/luzhipeng/projects/modal_maya/maya_pyqt/specs/001-pyqt-uv-pyqt/spec.md`

## Execution Flow (/plan command scope)
```
1. Load feature spec from Input path
   → If not found: ERROR "No feature spec at {path}"
2. Fill Technical Context (scan for NEEDS CLARIFICATION)
   → Detect Project Type from file system structure or context (web=frontend+backend, mobile=app+api)
   → Set Structure Decision based on project type
3. Fill the Constitution Check section based on the content of the constitution document.
4. Evaluate Constitution Check section below
   → If violations exist: Document in Complexity Tracking
   → If no justification possible: ERROR "Simplify approach first"
   → Update Progress Tracking: Initial Constitution Check
5. Execute Phase 0 → research.md
   → If NEEDS CLARIFICATION remain: ERROR "Resolve unknowns"
6. Execute Phase 1 → contracts, data-model.md, quickstart.md, agent-specific template file (e.g., `CLAUDE.md` for Claude Code, `.github/copilot-instructions.md` for GitHub Copilot, `GEMINI.md` for Gemini CLI, `QWEN.md` for Qwen Code, or `AGENTS.md` for all other agents).
7. Re-evaluate Constitution Check section
   → If new violations: Refactor design, return to Phase 1
   → Update Progress Tracking: Post-Design Constitution Check
8. Plan Phase 2 → Describe task generation approach (DO NOT create tasks.md)
9. STOP - Ready for /tasks command
```

**IMPORTANT**: The /plan command STOPS at step 7. Phases 2-4 are executed by other commands:
- Phase 2: /tasks command creates tasks.md
- Phase 3-4: Implementation execution (manual or via tools)

## Summary
Build a comprehensive PyQt-based desktop client for cloud rendering services that perfectly replicates all UI screens from screenshots and mind map specifications. The application uses strict MVC architecture with component-based UI development, centralized routing, and QSS styling. Users can submit 3D rendering jobs (Maya, Max, Blender, C4D, UE), monitor progress in real-time, manage accounts, configure software environments, and download completed renders.

## Technical Context
**Language/Version**: Python 3.10+ (for modern type hints and dataclasses)
**Primary Dependencies**: PyQt6 (modern Qt6 bindings), uv (environment/dependency manager), requests (HTTP client for API)
**Storage**: Local JSON files for config/cache, SQLite for local job history, cloud API for persistent data
**Testing**: pytest + pytest-qt (Qt testing framework) + pytest-mock
**Target Platform**: Cross-platform desktop (Windows 10+, macOS 11+, Linux)
**Project Type**: Single desktop application with MVC architecture
**UI Implementation**: Pure Python code (no .ui files), QSS stylesheets for theming, component-based widgets
**Performance Goals**: UI responsiveness <16ms (60fps), real-time job progress updates every 2-5s, smooth table scrolling with 1000+ jobs
**Constraints**: Pixel-perfect UI matching screenshots, strict MVC separation, all navigation via Router, reusable components only
**Scale/Scope**: 20+ screens, 50+ reusable components, support for 1000+ concurrent jobs in UI

## Constitution Check
*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**I. MVC Architecture**: ✅ PASS
- Design enforces strict separation: Models (data/business logic), Views (UI only), Controllers (coordination)
- Directory structure: `src/models/`, `src/views/`, `src/controllers/` with clear boundaries
- No violations planned

**II. Component-Based Development**: ✅ PASS
- All reusable UI elements (tables, buttons, forms, dialogs) will be standalone components in `src/views/components/`
- Each component self-contained with single responsibility
- Signal/slot communication only

**III. Router-Based Navigation**: ✅ PASS
- Centralized Router in `src/router/router.py` will handle all screen transitions
- Routes declaratively registered in `src/router/routes.py`
- Supports nested routes (e.g., Settings → Software Config → Add Config)
- Navigation history and back/forward support included

**IV. Base Class Inheritance**: ✅ PASS
- BaseView, BaseController, BaseModel will provide common functionality
- All screens inherit from appropriate base classes
- Template methods for lifecycle hooks (on_init, on_show, on_hide, etc.)

**V. PyQt Best Practices**: ✅ PASS
- Pure Python code for layouts (as specified in requirements)
- QSS stylesheets for all styling (no inline styles)
- Qt Resource System (.qrc) for images/icons
- Proper signal/slot typing and thread safety (QThread for background tasks)
- Parent-child ownership model for memory management

**VI. Screen-to-Spec Fidelity**: ✅ PASS
- All 11 screenshots will be matched pixel-perfectly
- Mind map features (5 main sections, 20+ screens) fully implemented
- Visual verification checklist for each screen
- Dark theme matching exact colors from screenshots

**VII. Testability**: ✅ PASS
- pytest + pytest-qt for all layers
- Models: unit tests for validation and business logic
- Controllers: tests for state management
- Views: signal emission tests
- Integration tests for navigation flows

**Initial Assessment**: All constitutional principles satisfied. No violations or complexity deviations required.

## Project Structure

### Documentation (this feature)
```
specs/[###-feature]/
├── plan.md              # This file (/plan command output)
├── research.md          # Phase 0 output (/plan command)
├── data-model.md        # Phase 1 output (/plan command)
├── quickstart.md        # Phase 1 output (/plan command)
├── contracts/           # Phase 1 output (/plan command)
└── tasks.md             # Phase 2 output (/tasks command - NOT created by /plan)
```

### Source Code (repository root)
```
src/
├── models/                    # Data models and business logic
│   ├── __init__.py
│   ├── base_model.py         # Base class for all models
│   ├── user.py               # User, SubAccount, Device models
│   ├── render_job.py         # RenderJob, Asset, RenderLog models
│   ├── config.py             # SoftwareConfig, AppSettings models
│   ├── download.py           # Download model
│   ├── notification.py       # Notification model
│   └── transaction.py        # Transaction model
│
├── views/                     # UI layer (PyQt6 widgets)
│   ├── __init__.py
│   ├── base_view.py          # Base class for all views
│   ├── components/           # Reusable UI components
│   │   ├── __init__.py
│   │   ├── data_table.py    # Custom table widget (sortable, filterable)
│   │   ├── search_bar.py    # Search input with icon
│   │   ├── dropdown.py      # Custom dropdown/combobox
│   │   ├── progress_bar.py  # Progress indicator with percentage
│   │   ├── status_badge.py  # Colored status labels
│   │   ├── card.py          # Container card component
│   │   ├── sidebar.py       # Navigation sidebar
│   │   ├── header.py        # Top header with user info
│   │   ├── pagination.py    # Table pagination controls
│   │   └── modal.py         # Modal dialog base
│   ├── screens/             # Full-screen views
│   │   ├── __init__.py
│   │   ├── login_screen.py       # Phone/WeChat login
│   │   ├── main_window.py        # Main application window with sidebar
│   │   ├── render_jobs_screen.py # 渲染作业 list
│   │   ├── analysis_screen.py    # 分析列表
│   │   ├── my_uploads_screen.py  # 我的上传
│   │   ├── my_downloads_screen.py # 我的下载
│   │   ├── account_screen.py     # 我的账号 (profile, balance, sub-accounts)
│   │   ├── settings_screen.py    # 设置 (general, notifications, download, help, version)
│   │   └── software_config_screen.py # 软件插件配置
│   └── dialogs/             # Modal dialogs
│       ├── __init__.py
│       ├── render_detail_dialog.py    # Job detail with logs/preview
│       ├── date_range_dialog.py       # Time range picker
│       ├── confirm_dialog.py          # Confirmation dialogs
│       ├── add_config_dialog.py       # Add software config
│       └── feedback_dialog.py         # Feedback form
│
├── controllers/               # Application controllers
│   ├── __init__.py
│   ├── base_controller.py    # Base controller with common operations
│   ├── auth_controller.py    # Authentication logic
│   ├── job_controller.py     # Render job operations
│   ├── account_controller.py # Account management
│   ├── config_controller.py  # Settings and configurations
│   └── download_controller.py # Download management
│
├── router/                    # Navigation system
│   ├── __init__.py
│   ├── router.py             # Router implementation with history
│   └── routes.py             # Route registration and definitions
│
├── services/                  # External integrations
│   ├── __init__.py
│   ├── api_service.py        # REST API client for cloud backend
│   ├── storage_service.py    # Local storage (SQLite, JSON config)
│   ├── upload_service.py     # File upload with progress tracking
│   ├── download_service.py   # File download with resume support
│   └── env_detector.py       # Detect software/plugin environment
│
├── utils/                     # Shared utilities
│   ├── __init__.py
│   ├── validators.py         # Input validation helpers
│   ├── formatters.py         # Data formatting (dates, sizes, costs)
│   ├── constants.py          # App constants and enums
│   └── logger.py             # Logging configuration
│
└── main.py                    # Application entry point

resources/                     # Qt resources
├── icons/                     # Application icons
├── images/                    # UI images and screenshots
├── styles/                    # QSS stylesheets
│   ├── main.qss              # Main dark theme
│   └── components.qss        # Component-specific styles
└── resources.qrc             # Qt resource file

tests/
├── unit/                      # Unit tests for models/utils
│   ├── test_models.py
│   ├── test_validators.py
│   └── test_formatters.py
├── integration/               # Integration tests for controllers/services
│   ├── test_auth_flow.py
│   ├── test_job_submission.py
│   └── test_navigation.py
└── fixtures/                  # Test data and mocks
    ├── mock_api_responses.json
    └── sample_jobs.json

pyproject.toml                 # uv project configuration
uv.lock                        # uv lockfile
.python-version                # Python version (3.10+)
```

**Structure Decision**: Single desktop application structure following constitutional MVC pattern. The `src/` directory contains four primary layers (models, views, controllers, services) plus routing and utilities. Views are subdivided into reusable components, full screens, and dialogs. All UI is pure Python code with QSS styling per requirements.

## Phase 0: Outline & Research
1. **Extract unknowns from Technical Context** above:
   - For each NEEDS CLARIFICATION → research task
   - For each dependency → best practices task
   - For each integration → patterns task

2. **Generate and dispatch research agents**:
   ```
   For each unknown in Technical Context:
     Task: "Research {unknown} for {feature context}"
   For each technology choice:
     Task: "Find best practices for {tech} in {domain}"
   ```

3. **Consolidate findings** in `research.md` using format:
   - Decision: [what was chosen]
   - Rationale: [why chosen]
   - Alternatives considered: [what else evaluated]

**Output**: research.md with all NEEDS CLARIFICATION resolved

## Phase 1: Design & Contracts
*Prerequisites: research.md complete*

1. **Extract entities from feature spec** → `data-model.md`:
   - Entity name, fields, relationships
   - Validation rules from requirements
   - State transitions if applicable

2. **Generate API contracts** from functional requirements:
   - For each user action → endpoint
   - Use standard REST/GraphQL patterns
   - Output OpenAPI/GraphQL schema to `/contracts/`

3. **Generate contract tests** from contracts:
   - One test file per endpoint
   - Assert request/response schemas
   - Tests must fail (no implementation yet)

4. **Extract test scenarios** from user stories:
   - Each story → integration test scenario
   - Quickstart test = story validation steps

5. **Update agent file incrementally** (O(1) operation):
   - Run `.specify/scripts/bash/update-agent-context.sh claude`
     **IMPORTANT**: Execute it exactly as specified above. Do not add or remove any arguments.
   - If exists: Add only NEW tech from current plan
   - Preserve manual additions between markers
   - Update recent changes (keep last 3)
   - Keep under 150 lines for token efficiency
   - Output to repository root

**Output**: data-model.md, /contracts/*, failing tests, quickstart.md, agent-specific file

## Phase 2: Task Planning Approach
*This section describes what the /tasks command will do - DO NOT execute during /plan*

**Task Generation Strategy**:

The /tasks command will generate a comprehensive, ordered task list from Phase 1 artifacts:

1. **From API Contract** (`contracts/api_contract.yaml`):
   - Each endpoint group → API client method + contract test [P]
   - Authentication endpoints → Auth service implementation
   - Jobs endpoints → Job service implementation
   - Total: ~15 contract test tasks

2. **From Data Model** (`data-model.md`):
   - Each model class (User, RenderJob, etc.) → model file + unit tests [P]
   - Total: 11 model tasks (matching 11 entities)
   - BaseModel implementation → all others depend on this

3. **From Quickstart Scenarios** (`quickstart.md`):
   - Each of 8 user scenarios → integration test task
   - Complete workflow scenario → end-to-end test
   - Total: 9 integration test tasks

4. **From Constitution & Architecture**:
   - Base classes (BaseView, BaseController, BaseModel) → 3 tasks
   - Router system → 2 tasks (router.py, routes.py)
   - Each of 10 reusable components → component file + test [P]
   - Total: ~15 component tasks

5. **From Screenshots** (11 screens):
   - Each screen → View + Controller + route registration
   - Screen order: Login → Main → Jobs → Analysis → Uploads → Downloads → Account → Settings → Software Config → Dialogs
   - Total: ~11 screen implementation tasks

6. **Supporting Infrastructure**:
   - Project setup (uv, pyproject.toml, .python-version) → 1 task
   - Qt resources (QSS, icons, resource compilation) → 2 tasks
   - Services (API, storage, upload, download, env detector) → 5 tasks [P]
   - Utils (validators, formatters, constants, logger) → 4 tasks [P]
   - Database schema setup → 1 task

**Ordering Strategy**:

Phase structure following TDD and dependency order:
```
Phase 3.1: Setup (5 tasks)
  - Project initialization
  - Base classes
  - Router system
  - Qt resources setup
  - Database initialization

Phase 3.2: Models & Services (25 tasks, many [P])
  - All 11 model classes with tests [P]
  - All 5 service classes with contract tests [P]
  - Utils and validators [P]

Phase 3.3: UI Components (10 tasks, all [P])
  - Base reusable components
  - Each can be built in parallel

Phase 3.4: Screens & Controllers (20 tasks)
  - Login screen (first)
  - Main window + sidebar
  - Each main screen (Jobs, Downloads, Settings, etc.)
  - Dialogs and modals
  - Route registration for each

Phase 3.5: Integration & Testing (12 tasks)
  - 8 user scenario integration tests
  - End-to-end workflow test
  - Visual verification against screenshots
  - Performance testing
  - Cross-platform testing

Phase 3.6: Polish & Documentation (5 tasks)
  - QSS refinements to match screenshots
  - Accessibility improvements
  - Error handling edge cases
  - User documentation
  - Developer README
```

**Parallel Execution Opportunities**:
- All models can be built in parallel (different files)
- All services can be built in parallel (different files)
- All UI components can be built in parallel (different files)
- Unit tests can run concurrently
- Multiple screens can be built in parallel after base components exist

**Estimated Output**:
- Total: ~80-90 numbered, ordered tasks
- ~40 tasks marked [P] for parallel execution
- Organized into 6 phases for clarity

**Dependencies**:
- BaseModel blocks all other models
- BaseView/BaseController block all screens
- Router blocks screen navigation
- Components block screen implementations
- Services block controllers
- Models block services and controllers

**IMPORTANT**: This phase is executed by the /tasks command, NOT by /plan

## Phase 3+: Future Implementation
*These phases are beyond the scope of the /plan command*

**Phase 3**: Task execution (/tasks command creates tasks.md)  
**Phase 4**: Implementation (execute tasks.md following constitutional principles)  
**Phase 5**: Validation (run tests, execute quickstart.md, performance validation)

## Complexity Tracking
*Fill ONLY if Constitution Check has violations that must be justified*

No constitutional violations. All principles satisfied without deviations.

## Progress Tracking
*This checklist is updated during execution flow*

**Phase Status**:
- [x] Phase 0: Research complete (/plan command)
- [x] Phase 1: Design complete (/plan command)
- [x] Phase 2: Task planning complete (/plan command - describe approach only)
- [ ] Phase 3: Tasks generated (/tasks command)
- [ ] Phase 4: Implementation complete
- [ ] Phase 5: Validation passed

**Gate Status**:
- [x] Initial Constitution Check: PASS
- [x] Post-Design Constitution Check: PASS
- [x] All NEEDS CLARIFICATION resolved
- [x] Complexity deviations documented (none)

**Artifacts Generated**:
- [x] plan.md (this file)
- [x] research.md (10 research areas, all decisions documented)
- [x] data-model.md (11 entities, full validation rules)
- [x] contracts/api_contract.yaml (OpenAPI 3.0 spec, 40+ endpoints)
- [x] quickstart.md (8 user scenarios + integration test)

**Ready for Next Phase**: ✅ YES - Run `/tasks` command to generate tasks.md

---
*Based on Constitution v1.0.0 - See `.specify/memory/constitution.md`*
