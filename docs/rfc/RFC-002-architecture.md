# RFC-002: Architecture

| Status | Accepted |
|---------|----------|
| Version | 1.0 |
| Author | Hernan Milers |
| Created | 2026-07-02 |
| Last Updated | 2026-07-02 |

---

# Overview

This document defines the architectural principles of GitHub Project Generator (GPG).

The primary objective is to build a maintainable, extensible and provider-independent application capable of managing project management platforms using a declarative approach.

The architecture prioritizes:

- Separation of concerns
- Provider independence
- Strong typing
- Testability
- Extensibility
- Simplicity

---

# Architectural Style

GitHub Project Generator follows a simplified Clean Architecture.

The business domain is placed at the center of the application.

External technologies such as GitHub APIs, YAML files, the command-line interface or future AI integrations are considered implementation details surrounding the core domain.

```
                   CLI
                    │
                    ▼
            Application Layer
                    │
                    ▼
               Domain Model
                    │
                    ▼
          Provider Interfaces
                    │
        ┌───────────┴───────────┐
        ▼                       ▼
 GitHub Provider          Future Providers
```

---

# Architectural Goals

The architecture is designed to achieve the following goals.

## Independence

Business rules must never depend on GitHub.

## Extensibility

Adding a new provider should not require changes to the domain model.

## Testability

Every component should be testable in isolation.

## Maintainability

Each module should have a single responsibility.

## Predictability

The execution flow must always be deterministic.

---

# Layers

## Domain

The Domain layer represents the business concepts of the application.

Examples include:

- Project
- Phase
- Epic
- Feature
- Task
- Label
- Milestone
- Custom Field
- View

The Domain layer contains:

- Business entities
- Value objects
- Enumerations
- Business rules

The Domain layer MUST NOT depend on:

- GitHub
- YAML
- CLI
- Logging
- Network
- Filesystem

---

## Application

The Application layer orchestrates business use cases.

Examples include:

- Load Project
- Validate Configuration
- Build Domain Model
- Plan Changes
- Apply Changes
- Synchronize Project

The Application layer coordinates the workflow but never communicates directly with GitHub.

Instead, it relies on Provider interfaces.

---

## Infrastructure

The Infrastructure layer contains all external implementations.

Examples:

- GitHub API
- GraphQL
- GitHub CLI
- YAML Loader
- File System
- Logging

Infrastructure implements interfaces defined by the application.

---

## CLI

The CLI acts as the application's entry point.

Its responsibilities are limited to:

- Parsing commands
- Parsing options
- Displaying output
- Calling Application services

The CLI must never contain business logic.

---

# Execution Flow

The application executes the following pipeline.

```
Load Configuration
        │
        ▼
Validate Configuration
        │
        ▼
Build Domain Model
        │
        ▼
Generate Execution Plan
        │
        ▼
Apply Changes
        │
        ▼
Generate Report
```

Each stage has a single responsibility.

No stage should perform work belonging to another stage.

---

# Domain Model

The Domain Model represents the desired state of the project.

It is completely independent of:

- YAML
- GitHub
- GraphQL
- REST
- CLI

The Domain Model is the central component of the application.

Everything else exists to load it, validate it, compare it or persist it.

---

# Providers

External systems are accessed through Provider interfaces.

```
ProjectProvider
        │
        ├──────── GitHubProvider
        ├──────── GitLabProvider
        ├──────── JiraProvider
        └──────── AzureDevOpsProvider
```

Application services communicate only with the Provider interface.

They never reference concrete implementations.

---

# Planning Engine

One of the key architectural components is the Planning Engine.

Instead of executing changes immediately, GPG first compares:

Current State

versus

Desired State

The result is an Execution Plan.

Example:

```
+ Create Label "backend"

+ Create Milestone "MVP"

~ Update Issue "Authentication"

- Remove View "Old Dashboard"
```

The Planning Engine never modifies external systems.

Its sole responsibility is generating the execution plan.

---

# Execution Engine

The Execution Engine receives an Execution Plan and performs the required operations.

It does not decide what should happen.

It only executes the approved plan.

---

# Validation

Validation is performed before any interaction with external systems.

Validation includes:

- YAML syntax
- Schema validation
- Required fields
- Duplicate identifiers
- Invalid references
- Dependency validation

If validation fails, execution stops immediately.

---

# Dependency Rules

The following dependency rules are mandatory.

```
CLI
    ↓

Application
    ↓

Domain
    ↓

Interfaces
    ↓

Infrastructure
```

Dependencies may only point downward.

The Domain layer must never depend on Infrastructure.

---

# Guiding Principles

The architecture follows these principles.

- Keep the Domain independent.
- Prefer composition over inheritance.
- Keep modules small and focused.
- Design for extensibility.
- Prefer explicitness over magic.
- Favor readability over cleverness.
- Fail fast.
- Validate early.

---

# Future Evolution

The architecture is intentionally provider-independent.

Future versions may include:

- GitLab support
- Jira support
- Azure DevOps support
- AI-assisted backlog generation
- Interactive project templates

None of these features should require changes to the Domain layer.

---

# Conclusion

The Domain Model is the heart of GitHub Project Generator.

Everything else is an implementation detail.

Any future architectural decision must preserve this principle.