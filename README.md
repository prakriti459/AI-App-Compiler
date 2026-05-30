# AI App Compiler

A compiler-inspired system that converts natural language requirements into structured application configurations.

## Overview

This project demonstrates a multi-stage generation pipeline that transforms user requirements into:

* Database Schema
* API Schema
* UI Schema
* Authentication Rules
* Runtime Preview

The system includes validation and repair mechanisms to ensure consistency across generated layers.

---

## Architecture

```text
User Prompt
      ↓
Intent Extraction
      ↓
System Design
      ↓
Schema Generation
      ↓
Validation Engine
      ↓
Repair Engine
      ↓
Runtime Simulation
      ↓
Final Application Configuration
```

---

## Pipeline Stages

### 1. Intent Extraction

Extracts:

* Application Name
* Features
* Roles
* Assumptions

Example:

```json
{
  "app_name": "CRM",
  "features": ["login", "contacts", "payments"],
  "roles": ["admin", "user"]
}
```

### 2. System Design

Generates:

* Entities
* Pages
* API Groups

### 3. Schema Generation

Creates:

* Database Schema
* API Endpoints
* UI Pages
* Authentication Roles

### 4. Validation Engine

Checks:

* Missing tables
* Missing endpoints
* Missing pages
* Basic schema consistency

Returns:

```json
{
  "valid": true,
  "errors": [],
  "consistency_score": 100
}
```

### 5. Repair Engine

Automatically repairs detected issues without regenerating the entire pipeline.

### 6. Runtime Simulation

Simulates execution of the generated configuration by creating runtime page previews.

Example:

```json
{
  "runtime_preview": [
    {
      "page": "dashboard",
      "status": "generated"
    }
  ]
}
```

---

## Features

* Multi-stage architecture
* Deterministic generation
* Validation layer
* Repair engine
* Runtime simulation
* Structured JSON output
* Evaluation dataset support
* Consistency scoring

---

## Example Input

Build CRM with login, contacts, payments and admin dashboard

## Example Output

```json
{
  "intent": {
    "app_name": "CRM",
    "features": [
      "login",
      "contacts",
      "payments"
    ]
  },
  "design": {
    "entities": [
      "users",
      "contacts",
      "payments"
    ]
  },
  "validation": {
    "valid": true,
    "consistency_score": 100
  },
  "runtime_preview": [
    {
      "page": "dashboard",
      "status": "generated"
    }
  ]
}
```

---

## Failure Handling

The system handles:

* Vague prompts
* Missing features
* Incomplete requirements

When requirements are underspecified, assumptions are recorded and returned in the generated configuration.

Example:

```json
{
  "assumptions": [
    "No features specified, using default configuration"
  ]
}
```

---

## Evaluation Dataset

The project includes:

### Standard Dataset

* 10 standard application prompts

### Edge Case Dataset

* 10 edge-case prompts

Examples:

* Ambiguous requirements
* Missing requirements
* Conflicting requirements
* Underspecified applications

Used for evaluating:

* Success Rate
* Validation Failures
* Average Retries
* Latency
* Consistency Score

---

## Metrics

The system tracks:

* Success Rate
* Average Retries
* Validation Failures
* Latency
* Consistency Score

---

## Tech Stack

* Python
* FastAPI
* Pydantic
* Uvicorn

---

## Design Decisions

### Why Multi-Stage Generation?

Breaking generation into stages improves:

* Debuggability
* Reliability
* Explainability
* Maintainability

### Why Validation?

Generated configurations may contain inconsistencies. Validation ensures outputs remain usable and structured.

### Why Repair Instead of Full Regeneration?

Localized repair reduces unnecessary recomputation and improves reliability.

### Why Runtime Simulation?

The runtime preview demonstrates execution awareness by showing how generated configurations could be consumed by an application runtime.

---

## Future Improvements

* OpenAI / Anthropic Integration
* Advanced Validation Rules
* Dynamic Runtime Generation
* Interactive Frontend
* Advanced Cross-Layer Consistency Checks
