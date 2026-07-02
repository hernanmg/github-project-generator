# RFC-003: Project Lifecycle

| Status | Accepted |
|---------|----------|
| Version | 1.0 |
| Author | Hernan Milers |
| Created | 2026-07-02 |
| Last Updated | 2026-07-02 |

---

# Overview

This document defines the execution lifecycle of GitHub Project Generator (GPG).

Every command executed by GPG follows the same lifecycle regardless of the selected provider.

The objective is to ensure a predictable, deterministic and safe execution flow.

---

# Lifecycle

Every execution follows the pipeline below.

```
Load
  │
  ▼
Validate
  │
  ▼
Build
  │
  ▼
Plan
  │
  ▼
Apply
  │
  ▼
Report
```

Each stage has one responsibility.

Each stage receives the output from the previous stage.

No stage may skip another.

---

# Stage 1 — Load

Purpose:

Load every configuration file required by the project.

Examples:

- project.yaml
- labels.yaml
- milestones.yaml
- fields.yaml
- views.yaml
- backlog/*.yaml

Responsibilities:

- Read files
- Parse YAML
- Resolve includes
- Load configuration

Output:

Raw configuration objects.

The Load stage performs no validation.

---

# Stage 2 — Validate

Purpose:

Ensure the configuration is correct before any processing begins.

Validation includes:

- YAML syntax
- Required fields
- Invalid values
- Duplicate identifiers
- Broken references
- Invalid dependencies

If validation fails:

Execution stops immediately.

No provider is contacted.

Output:

Validated configuration.

---

# Stage 3 — Build

Purpose:

Transform validated configuration into the Domain Model.

Responsibilities:

- Create domain entities
- Resolve relationships
- Normalize values
- Build object graph

Output:

Project Model

At this point the application no longer works with YAML.

Everything becomes strongly typed domain objects.

---

# Stage 4 — Plan

Purpose:

Compare the desired state with the current provider state.

Inputs:

Desired State

Current State

Output:

Execution Plan

Example:

+ Create Label

+ Create Milestone

~ Update Issue

- Delete View

The Planning stage performs no modifications.

It only computes differences.

---

# Stage 5 — Apply

Purpose:

Execute the approved Execution Plan.

Responsibilities:

- Create resources
- Update resources
- Delete resources
- Retry transient failures
- Track execution status

Apply never computes changes.

It only executes them.

---

# Stage 6 — Report

Purpose:

Generate execution feedback.

Example:

Execution Summary

Resources Created

Resources Updated

Resources Deleted

Warnings

Execution Time

The Report stage never modifies external systems.

---

# Error Handling

Errors stop execution immediately unless explicitly recoverable.

Errors are classified as:

Configuration Errors

Validation Errors

Provider Errors

Execution Errors

Unexpected Errors

Each category produces a meaningful message for the user.

---

# Lifecycle Principles

The execution lifecycle follows these principles.

## Fail Fast

Detect problems as early as possible.

---

## Validate Before Execute

No external changes occur before validation completes successfully.

---

## Immutable Input

Configuration files are never modified.

---

## Deterministic Execution

The same input always produces the same execution plan.

---

## Idempotency

Running the same configuration repeatedly should produce no additional changes.

---

## Separation of Responsibilities

Each stage performs one task only.

---

# Dry Execution

Planning and execution are intentionally separated.

```
gpg plan
```

Produces an Execution Plan.

```
gpg apply
```

Executes that plan.

This approach minimizes unintended modifications.

---

# Future Evolution

Future lifecycle stages may include:

Policy Validation

AI Recommendations

Approval Workflows

Parallel Execution

Caching

These additions must preserve the existing lifecycle.

---

# Conclusion

The execution lifecycle defines how every command behaves.

Regardless of the selected provider or configuration, every execution follows the same predictable pipeline.

This lifecycle is one of the fundamental architectural pillars of GitHub Project Generator.