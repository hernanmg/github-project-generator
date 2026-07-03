# RFC-004: Domain Model

| Status | Accepted |
|---------|----------|
| Version | 1.0 |
| Author | Hernan Milers |
| Created | 2026-07-02 |
| Last Updated | 2026-07-02 |

---

# Overview

This document defines the Domain Model of GitHub Project Generator (GPG).

The Domain Model represents the desired state of a project independently of any provider implementation.

It is the core of the application and contains the business entities, their relationships and the rules that govern them.

The Domain Model is completely independent from:

- GitHub
- YAML
- CLI
- GraphQL
- REST APIs
- File System

---

# Domain Hierarchy

The project is organized using the following hierarchy.

```
Project
│
├── Phase
│   ├── Epic
│   │   ├── Feature
│   │   │   └── Task
```

This hierarchy represents the logical organization of work inside a project.

---

# Entities

## Project

The Project entity represents the complete project definition.

Responsibilities:

- Own all Phases
- Own project metadata
- Define the project configuration

A Project is the root entity of the domain.

---

## Phase

A Phase groups related Epics according to the project lifecycle.

Examples:

- Foundation
- MVP
- Production
- Maintenance

Responsibilities:

- Organize work
- Define execution order
- Group Epics

A Phase belongs to exactly one Project.

---

## Epic

An Epic represents a major functional area.

Examples:

- Authentication
- Dashboard
- Billing

Responsibilities:

- Group Features
- Define business capabilities

An Epic belongs to exactly one Phase.

---

## Feature

A Feature represents a deliverable functionality.

Examples:

- Login
- User Profile
- Export Report

Responsibilities:

- Group Tasks
- Represent implementation goals

A Feature belongs to exactly one Epic.

---

## Task

A Task represents the smallest unit of work.

Examples:

- Create API endpoint
- Design UI
- Write unit tests

Responsibilities:

- Represent executable work

A Task belongs to exactly one Feature.

---

# Supporting Entities

## Label

Represents a project label.

Examples:

- backend
- frontend
- bug
- enhancement

---

## Milestone

Represents a delivery milestone.

Examples:

- MVP
- Beta
- Version 1.0

---

## Custom Field

Represents a GitHub Project custom field.

Examples:

- Priority
- Status
- Module
- Estimate

---

## View

Represents a project visualization.

Examples:

- Board
- Table
- Roadmap

---

# Relationships

The domain model follows these relationships.

```
Project
 ├── Phases
      ├── Epics
            ├── Features
                  ├── Tasks

Project
 ├── Labels
 ├── Milestones
 ├── Fields
 └── Views
```

Every relationship is explicit.

No entity may exist without its parent.

---

# Domain Rules

The following rules always apply.

- A Project contains one or more Phases.
- A Phase contains one or more Epics.
- An Epic contains one or more Features.
- A Feature contains one or more Tasks.
- Labels belong to a Project.
- Milestones belong to a Project.
- Fields belong to a Project.
- Views belong to a Project.

---

# Identity

Each entity must define a unique identifier.

Example:

```
project.id

phase.id

epic.id

feature.id

task.id
```

Identifiers must be unique within their parent scope.

---

# Domain Independence

The Domain Model never contains:

- API calls
- HTTP clients
- YAML parsing
- File access
- Logging
- Console output

Its only responsibility is representing the business domain.

---

# Invariants

The following conditions must always be true.

- Every Project has at least one Phase.
- Every Phase belongs to one Project.
- Every Epic belongs to one Phase.
- Every Feature belongs to one Epic.
- Every Task belongs to one Feature.

Violating any invariant invalidates the Project Model.

---

# Domain Principles

The Domain Model follows these principles.

- Strong typing
- Explicit relationships
- Immutable business rules
- Provider independence
- Single responsibility
- Predictable behavior

---

# Conclusion

The Domain Model is the central representation of a project inside GPG.

All lifecycle stages operate on this model after the Build stage.

Any future provider must adapt to the Domain Model rather than modifying it.