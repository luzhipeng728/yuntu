<!--
Sync Impact Report:
Version: 1.0.0 (Initial constitution)
Created: 2025-10-04
Modified Principles: N/A (initial creation)
Added Sections: All core principles and governance
Removed Sections: N/A
Templates Status:
  ✅ plan-template.md - reviewed and compatible
  ✅ spec-template.md - reviewed and compatible
  ✅ tasks-template.md - reviewed and compatible
Follow-up TODOs: None
-->

# 盛世云图 PyQt Client Constitution

## Core Principles

### I. MVC Architecture (NON-NEGOTIABLE)
The application MUST strictly follow the Model-View-Controller pattern:
- **Models**: Contain data structures and business logic only, no UI code
- **Views**: Handle UI rendering and user interaction, no business logic
- **Controllers**: Coordinate between Models and Views, manage application flow
- All three layers MUST be in separate directories with clear boundaries
- Cross-layer communication MUST follow established patterns only (Controller → Model, Controller → View, View → Controller via signals)

**Rationale**: MVC ensures maintainability, testability, and clear separation of concerns. This is critical for a complex multi-screen application with extensive navigation logic.

### II. Component-Based Development
Every reusable UI element MUST be implemented as a standalone component:
- Components MUST be self-contained and independently testable
- Each component MUST have a clear, single responsibility
- Components MUST communicate via Qt signals/slots only
- Common components (tables, forms, dialogs) MUST be placed in `src/views/components/`
- Component APIs MUST be documented with usage examples

**Rationale**: Reusable components accelerate development, ensure UI consistency, and reduce code duplication across the 20+ screens identified in the mind map.

### III. Router-Based Navigation
All screen navigation MUST go through a centralized Router system:
- Router MUST maintain navigation history and state
- All view transitions MUST be declarative (register routes, not imperative navigation calls)
- Router MUST support nested routes for complex layouts (e.g., Settings → Software Config)
- Each screen MUST be registered with a unique route identifier
- Router MUST handle back/forward navigation automatically

**Rationale**: Centralized routing makes navigation logic testable, maintainable, and enables features like deep linking and navigation state persistence.

### IV. Base Class Inheritance
All Views and Controllers MUST inherit from framework base classes:
- `BaseView`: Provides common lifecycle methods, signal handling, standard layouts
- `BaseController`: Provides navigation, state management, common business operations
- `BaseModel`: Provides data validation, serialization, change notification
- Base classes MUST provide template methods for extension points
- Subclasses MUST NOT override private methods of base classes

**Rationale**: Consistent base classes enforce architectural patterns, reduce boilerplate, and ensure all screens follow the same lifecycle and communication patterns.

### V. PyQt Best Practices
Qt framework usage MUST follow established patterns:
- Use Qt Designer `.ui` files for complex layouts when beneficial
- Signals/slots MUST be strongly typed with proper signatures
- Resource files (icons, images) MUST be managed via Qt Resource System (`.qrc`)
- Thread safety MUST be ensured (UI operations only on main thread)
- Memory management MUST follow Qt parent-child ownership model

**Rationale**: Proper Qt usage prevents memory leaks, race conditions, and ensures compatibility with Qt's event loop and widget lifecycle.

### VI. Screen-to-Spec Fidelity
All UI implementations MUST match the provided screenshots and mind map specifications:
- Layout, spacing, colors MUST match screenshots exactly
- All functionality described in mind map MUST be implemented
- Navigation flows MUST follow the mind map hierarchy
- Feature completeness MUST be verified against mind map before marking screens done
- Any deviations MUST be documented and justified

**Rationale**: The client has provided detailed specifications in the mind map and screenshots. Meeting these specifications exactly is a project success criterion.

### VII. Testability
Every component MUST be independently testable:
- Models MUST have unit tests for business logic and validation
- Controllers MUST have tests for state management and flow logic
- Views MUST have tests for signal emission and state rendering
- Integration tests MUST verify screen navigation and data flow
- Mock objects MUST be used to isolate component testing

**Rationale**: A complex application with 20+ screens requires comprehensive testing to prevent regressions and ensure quality.

## Architecture Constraints

### Directory Structure
The project MUST follow this exact structure:
```
src/
├── models/           # Data models and business logic
│   ├── user.py
│   ├── task.py
│   └── config.py
├── views/            # UI components and screens
│   ├── components/   # Reusable UI components
│   ├── screens/      # Full-screen views
│   └── dialogs/      # Modal dialogs
├── controllers/      # Application controllers
│   ├── base_controller.py
│   └── task_controller.py
├── router/           # Navigation system
│   ├── router.py
│   └── routes.py
├── services/         # External integrations (API, storage)
│   ├── api_service.py
│   └── storage_service.py
└── utils/            # Shared utilities

resources/            # Qt resources (.qrc, images, icons)
tests/
├── unit/
├── integration/
└── fixtures/
```

### Technology Stack
- **Language**: Python 3.8+
- **UI Framework**: PyQt5 or PyQt6 (document choice in research.md)
- **Testing**: pytest + pytest-qt
- **Code Style**: PEP 8, enforced via black + flake8
- **Type Hints**: Required for all public APIs

### Screen Implementation Checklist
Each screen implementation MUST complete:
1. Model classes for screen data
2. View class inheriting from BaseView
3. Controller class inheriting from BaseController
4. Route registration in routes.py
5. Signal/slot connections documented
6. Unit tests for model and controller
7. Integration test for navigation flow
8. Visual verification against screenshot

## Development Workflow

### Feature Development Process
1. **Specification**: Review mind map and screenshots for feature requirements
2. **Design**: Identify required Models, Views, Controllers, Components
3. **Component Reuse**: Check if existing components can be reused
4. **Test-First**: Write tests for models and controllers before implementation
5. **Implement**: Build Model → Controller → View in that order
6. **Integrate**: Register routes, connect signals, test navigation
7. **Verify**: Compare against screenshots and mind map requirements

### Code Review Requirements
All code MUST pass review checks:
- MVC boundaries respected (no business logic in Views, no UI in Models)
- All public methods have type hints
- Components are properly isolated and testable
- Navigation uses Router, not direct view switching
- Qt best practices followed (proper signal/slot usage, memory management)
- Screenshots requirements met

### Quality Gates
Before merging:
- [ ] All tests pass
- [ ] Black and flake8 pass with no errors
- [ ] Visual comparison with screenshots complete
- [ ] Mind map feature checklist complete
- [ ] No cross-layer violations (Model/View/Controller separation)
- [ ] Component reuse maximized (no duplicate widgets)

## Governance

### Constitution Authority
This constitution supersedes all other development practices. When conflicts arise between this constitution and external patterns, this constitution takes precedence.

### Amendment Process
Changes to this constitution require:
1. Documentation of proposed change with rationale
2. Impact analysis on existing code
3. Migration plan for affected components
4. Approval before implementation

### Compliance Verification
All pull requests MUST verify:
- Adherence to MVC architecture
- Use of base classes for Views/Controllers
- Router usage for navigation
- Component reusability
- Fidelity to specifications (mind map + screenshots)

### Development Guidance
For runtime development decisions, refer to this constitution. When planning new features:
1. Consult mind map for requirements
2. Check screenshots for UI specifications
3. Identify reusable components
4. Follow MVC + Router pattern
5. Extend base classes, don't reinvent

**Version**: 1.0.0 | **Ratified**: 2025-10-04 | **Last Amended**: 2025-10-04
