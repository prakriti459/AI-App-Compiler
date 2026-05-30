
# AI App Compiler

A compiler-inspired system that converts natural language requirements into structured application configurations.

## Overview

This project demonstrates a multi-stage generation pipeline that transforms user requirements into:

* Database Schema
* API Schema
* UI Schema
* Authentication Rules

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
Final Application Configuration
```

---

## Pipeline Stages

### 1. Intent Extraction

Extracts:

* Application Name
* Features
* Roles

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
* Schema consistency

### 5. Repair Engine

Automatically repairs detected issues without regenerating the entire pipeline.

---

## Features

* Multi-stage architecture
* Deterministic generation
* Validation layer
* Repair engine
* Structured JSON output
* Evaluation dataset support

---

## Example Input

Build CRM with login, contacts, payments and admin dashboard

## Example Output

```json
{
  "intent": {
    "app_name": "CRM"
  },
  "design": {},
  "schema": {},
  "validation": {
    "valid": true
  }
}
```

---

## Evaluation Dataset

The project includes:

* 10 standard application prompts
* 10 edge-case prompts

Used for evaluating:

* Success Rate
* Validation Failures
* Retry Counts
* Latency

---

## Tech Stack

* Python
* FastAPI
* Pydantic
* Uvicorn

---

## Future Improvements

* OpenAI / Anthropic Integration
* Advanced Validation Rules
* Dynamic Runtime Generation
* Interactive Frontend
