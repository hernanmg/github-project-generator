# RFC-005: YAML Specification

| Status | Accepted |
|---------|----------|
| Version | 1.0 |
| Author | Hernan Milers |
| Created | 2026-07-02 |
| Last Updated | 2026-07-02 |

---

# Overview

This document defines the YAML specification used by GitHub Project Generator (GPG).

The YAML files describe the desired state of a project using a declarative approach.

The specification is provider-independent and serves as the primary input format for GPG.

---

# Design Goals

The YAML specification is designed to be:

- Human readable
- Easy to maintain
- Versionable
- Modular
- Extensible
- Strongly validated

---

# Project Structure

A project is composed of multiple YAML files.

```
project/
│
├── project.yaml
├── labels.yaml
├── milestones.yaml
├── fields.yaml
├── views.yaml
└── backlog/
    ├── foundation.yaml
    ├── authentication.yaml
    └── dashboard.yaml
```

Each file has a single responsibility.

---

# project.yaml

Defines the project metadata.

Example:

```yaml
name: GitHub Project Generator

description: Infrastructure as Code for GitHub Projects

owner: acme

repository: github-project-generator

visibility: private
```

---

# labels.yaml

Defines all project labels.

Example:

```yaml
labels:

  - id: backend
    name: Backend
    color: "0052CC"

  - id: frontend
    name: Frontend
    color: "1D76DB"

  - id: bug
    name: Bug
    color: "D73A4A"
```

---

# milestones.yaml

Defines project milestones.

Example:

```yaml
milestones:

  - id: foundation
    title: Foundation

  - id: mvp
    title: MVP
```

---

# fields.yaml

Defines custom project fields.

Example:

```yaml
fields:

  - id: priority
    name: Priority
    type: single_select

  - id: module
    name: Module
    type: text

  - id: estimate
    name: Estimate
    type: number
```

---

# views.yaml

Defines project views.

Example:

```yaml
views:

  - id: board
    name: Board
    layout: board

  - id: roadmap
    name: Roadmap
    layout: roadmap
```

---

# backlog

The backlog directory contains all work definitions.

Each file usually represents one project phase.

Example:

```
Foundation

Authentication

Dashboard

Payments
```

---

# Phase Definition

Example:

```yaml
phase:

  id: foundation

  name: Foundation

  description: Initial project setup

  epics:
```

---

# Epic Definition

Example:

```yaml
- id: architecture

  name: Architecture

  description: Project architecture
```

---

# Feature Definition

Example:

```yaml
features:

  - id: clean-architecture

    name: Define Clean Architecture

    description: Design the application architecture.
```

---

# Task Definition

Example:

```yaml
tasks:

  - id: domain-model

    name: Create domain entities

    description: Implement the domain model.
```

---

# Identifiers

Every entity defines an id.

Rules:

- lowercase
- kebab-case
- unique within its scope
- immutable

Example:

```
authentication

clean-architecture

user-profile

create-login-api
```

---

# References

Relationships are expressed using identifiers.

Example:

```yaml
milestone: foundation

labels:

  - backend

  - architecture
```

References are resolved during the Resolve stage.

---

# Validation Rules

The specification validates:

- required fields
- duplicate ids
- invalid references
- invalid field types
- invalid layouts
- invalid enum values

Validation occurs before the Build stage.

---

# File Independence

Every YAML file has a single responsibility.

No file should contain unrelated information.

Examples:

project.yaml

only project metadata

labels.yaml

only labels

fields.yaml

only fields

---

# Extensibility

New configuration files may be added without breaking existing projects.

Examples:

```
automation.yaml

permissions.yaml

templates.yaml

policies.yaml
```

Existing files remain unchanged.

---

# Compatibility

The YAML specification follows semantic versioning.

Breaking changes require a new major version.

Minor versions may introduce optional fields.

Patch versions may clarify validation rules without modifying the schema.

---

# Principles

The specification follows these principles.

- Declarative
- Explicit
- Readable
- Modular
- Predictable
- Provider Independent
- Backward Compatible

---

# Conclusion

The YAML specification defines the public configuration interface of GPG.

All project definitions must conform to this specification.

Future versions should extend the specification without breaking existing configurations whenever possible.