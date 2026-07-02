# RFC-001: Vision

| Status | Accepted |
|---------|----------|
| Version | 1.0 |
| Author | Hernan Milers |
| Created | 2026-07-02 |
| Last Updated | 2026-07-02 |

---

# Purpose

GitHub Project Generator (GPG) is an Infrastructure as Code (IaC) tool designed to create, configure and maintain GitHub Projects using declarative configuration files.

Instead of manually creating projects, labels, milestones, custom fields, views, issues and relationships through the GitHub web interface, users define the desired project structure using YAML files.

GPG validates the configuration, compares it with the current state of GitHub and applies only the required changes.

The repository becomes the single source of truth for the project configuration.

---

# Problem Statement

Creating a professional GitHub Project requires many repetitive manual steps.

Typical activities include:

- Creating labels
- Creating milestones
- Creating custom fields
- Configuring board views
- Creating Epics
- Creating Features
- Linking Issues
- Maintaining consistency across repositories

These tasks are repetitive, difficult to reproduce and impossible to review using a Pull Request.

There is currently no simple way to describe an entire GitHub Project declaratively and keep it synchronized over time.

---

# Goals

The project aims to:

- Describe GitHub Projects declaratively.
- Version project configuration using Git.
- Validate project definitions before execution.
- Synchronize only required changes.
- Reduce manual configuration.
- Provide a repeatable workflow.
- Support future providers besides GitHub.
- Deliver an excellent Developer Experience.

---

# Non Goals

GitHub Project Generator is **not** intended to replace GitHub.

The project will not implement:

- Source Control
- CI/CD Pipelines
- Sprint Management
- Time Tracking
- Agile Metrics
- Team Management
- Code Review

Those responsibilities remain part of GitHub or external tools.

---

# Target Audience

GitHub Project Generator is designed for:

- Freelancers
- Consultants
- Software Development Teams
- Startups
- Open Source Projects
- Enterprise Engineering Teams

---

# Core Principles

## Declarative First

Users describe the desired state instead of implementation steps.

---

## Infrastructure as Code

GitHub Projects should be managed exactly like infrastructure.

Configuration belongs inside the repository.

---

## Git as Source of Truth

The Git repository is the authoritative source.

GitHub reflects that state.

---

## Idempotency

Executing the same configuration multiple times must always produce the same result.

---

## Safety First

Potentially destructive operations must require explicit confirmation.

---

## Validation Before Execution

Every configuration must be validated before applying changes.

---

## Extensibility

The domain model must remain independent from any provider implementation.

---

## Documentation Driven

Architecture decisions must be documented before implementation.

---

# Success Criteria

The project will be considered successful when users can:

- Create a complete GitHub Project from configuration files.
- Reproduce projects consistently.
- Synchronize existing projects safely.
- Track configuration changes using Git.
- Extend the project without modifying the core domain.

---

# Long-Term Vision

The long-term vision is to become a provider-independent Project Infrastructure platform.

Future versions may support:

- GitHub
- GitLab
- Jira
- Azure DevOps

Additional capabilities may include:

- AI-assisted planning
- Automatic backlog generation
- Project templates
- Intelligent synchronization
- Project migrations

---

# Project Values

The project follows these values:

- Clarity over Cleverness
- Automation over Repetition
- Stability over Speed
- Documentation as a Feature
- Open by Design
- Simplicity over Complexity

---

# Conclusion

GitHub Project Generator aims to provide a simple, reliable and declarative approach to managing GitHub Projects.

The project prioritizes maintainability, reproducibility and extensibility over rapid feature growth.

Every architectural decision should support these principles.