<!--
  SYNC IMPACT REPORT
  ==================
  Version Change: 1.0.0 → 1.1.0
  
  Amendment Summary:
  - Added new principle VI: Chinese Language Communication
  - MINOR version bump (new principle added)
  - Rationale: Standardize project communication and documentation language
  
  Modified Principles:
  - [NEW] VI. Chinese Language Communication (中文沟通要求)
  
  Added Sections:
  - None (principle added to existing Core Principles section)
  
  Removed Sections:
  - None
  
  Templates Requiring Updates:
  - ✅ .specify/templates/plan-template.md (reviewed - no changes needed, language-agnostic)
  - ✅ .specify/templates/spec-template.md (reviewed - no changes needed, language-agnostic)
  - ✅ .specify/templates/tasks-template.md (reviewed - no changes needed, language-agnostic)
  - ✅ .specify/templates/checklist-template.md (reviewed - no changes needed, language-agnostic)
  
  Impact Analysis:
  - Documentation and communication should use Chinese language
  - Code comments, commit messages, PR descriptions should be in Chinese
  - User-facing content (UI, error messages, help text) should be in Chinese
  - Technical terms may use English when appropriate (e.g., variable names, API endpoints)
  
  Follow-up TODOs:
  - None - all placeholders filled
-->

# ChatBI POC Constitution

## Core Principles

### I. Function Size Discipline

Every backend function MUST strive to stay within 100 lines of code. This is a soft limit
that enforces readability and single-responsibility design.

**Rules**:
- Functions exceeding 100 lines require explicit justification in code comments
- Justification must explain why decomposition is impractical or harmful
- During code review, any function >100 lines without justification is rejected
- Refactoring to extract helper functions is the preferred solution

**Rationale**: Smaller functions are easier to test, understand, debug, and maintain.
They encourage modular design and reduce cognitive load during code review.

### II. Test-Driven Development (NON-NEGOTIABLE)

All backend code MUST have unit tests. Tests are written BEFORE implementation.

**Rules**:
- Write failing tests first (Red)
- Implement minimal code to pass (Green)
- Refactor while keeping tests green
- No code merges without corresponding tests
- Test code is first-class code: apply same quality standards

**Rationale**: TDD ensures testable design, validates requirements early, and prevents
regression. It's a non-negotiable foundation for backend reliability.

### III. Code Coverage Standards

Unit test coverage MUST meet defined thresholds to ensure quality.

**Rules**:
- Minimum 80% line coverage for all backend modules
- Critical business logic requires 95%+ coverage
- Coverage reports generated automatically in CI/CD pipeline
- Coverage must not decrease between versions (ratcheting)
- Exclusions require explicit justification and documentation

**Rationale**: High coverage reduces production bugs, enables confident refactoring,
and serves as documentation of intended behavior.

### IV. Backend Best Practices

Backend services MUST follow industry-standard architectural patterns.

**Rules**:
- Separation of concerns: models, services, controllers/routes clearly separated
- Dependency injection for testability and flexibility
- Error handling: all errors logged with context, user-facing errors sanitized
- Input validation: validate at API boundary, reject invalid requests early
- Logging: structured logs with correlation IDs for request tracing

**Rationale**: Consistent architecture reduces onboarding time, improves maintainability,
and enables team scalability.

### V. Maintainability & Documentation

Code MUST be self-documenting with strategic comments and documentation.

**Rules**:
- Public APIs documented with clear contracts (inputs, outputs, errors)
- Complex algorithms include explanation comments
- README files for each major module/service
- Inline comments explain "why", not "what" (code itself shows "what")
- Keep documentation in sync with code changes

**Rationale**: Documentation enables team collaboration, reduces knowledge silos,
and accelerates new developer onboarding.

### VI. Chinese Language Communication (中文沟通要求)

All project communication, documentation, and user-facing content MUST use Chinese
language as the primary language to ensure consistency and accessibility for the
target user base.

**Rules**:
- All specifications, plans, and design documents written in Chinese
- Code comments and inline documentation in Chinese
- Commit messages, pull request descriptions, and issue tracking in Chinese
- User-facing content (UI labels, error messages, help text) in Chinese
- README files and project documentation in Chinese
- Technical terms and identifiers (variable names, function names, API endpoints) may
  use English when industry-standard or more readable
- Code itself follows standard programming language conventions (English keywords)

**Rationale**: Using Chinese as the primary language ensures clear communication among
team members, reduces ambiguity in requirements and documentation, and provides better
user experience for Chinese-speaking users. This aligns with the project's target
audience and development team's native language.

## Quality Gates

Before any code is merged to main:

1. **Constitution Compliance Check**:
   - All functions reviewed for size (<100 lines or justified)
   - Unit tests present for all new/modified code
   - Coverage thresholds met (80% minimum, 95% for critical paths)
   - Architectural patterns followed
   - Documentation and comments in Chinese (where applicable)

2. **Automated Gates** (CI/CD):
   - All tests pass
   - Coverage reports generated and verified
   - Linting passes (code style consistency)
   - No critical security vulnerabilities

3. **Code Review Requirements**:
   - At least one approving review from team member
   - All reviewer comments addressed
   - Constitution violations explicitly justified and approved
   - Documentation completeness verified (Chinese language requirement)

## Development Workflow

1. **Feature Planning**:
   - Use `/speckit.specify` to create feature specifications (in Chinese)
   - Use `/speckit.plan` to create implementation plans (in Chinese)
   - Use `/speckit.tasks` to break down work (in Chinese)

2. **Test-First Implementation**:
   - Write failing unit tests based on specifications
   - Implement code to pass tests
   - Refactor while maintaining green tests
   - Ensure coverage meets standards
   - Add Chinese comments for complex logic

3. **Quality Validation**:
   - Run full test suite locally before push
   - Verify coverage reports meet thresholds
   - Review function sizes and complexity
   - Update documentation as needed (in Chinese)

4. **Code Review & Merge**:
   - Submit pull request with tests and implementation
   - Write PR description in Chinese explaining changes
   - Address review feedback
   - Verify CI/CD pipeline passes all gates
   - Merge only after all approvals

## Governance

**Constitutional Authority**: This constitution supersedes all other development practices
and guidelines. In case of conflict, constitution principles take precedence.

**Amendment Process**:
- Constitution amendments require team consensus and documentation of rationale
- Use `/speckit.constitution` command to propose and record amendments
- Version bump follows semantic versioning: MAJOR for breaking principle changes,
  MINOR for new principles, PATCH for clarifications
- All amendments include migration plan for existing code if applicable

**Compliance Review**:
- All pull requests MUST verify compliance with constitution principles
- Quarterly reviews to ensure constitution remains relevant and effective
- Violations tracked and reviewed for patterns indicating needed amendments
- New team members trained on constitution during onboarding

**Enforcement**:
- Automated gates enforce testable rules (coverage, tests present)
- Code reviewers enforce non-automatable rules (function size, documentation quality,
  Chinese language compliance)
- Complexity and exceptions MUST be justified explicitly
- Repeated violations trigger team discussion and potential process improvements

**Version**: 1.1.0 | **Ratified**: 2025-10-15 | **Last Amended**: 2025-10-15
