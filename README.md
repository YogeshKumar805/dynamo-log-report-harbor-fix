# Dynamo Log Report Harbor Fix

This repository contains a repaired version of the broken Terminal-Bench 2 (Harbor) task provided in the Dynamo assessment.

## Overview

The task requires parsing an Apache-style access log and generating a JSON report containing:

- Total request count
- Unique IP count
- Most frequently requested path

The original task contained multiple authoring defects that prevented it from conforming to Harbor TB2 standards.

## Issues Fixed

### 1. Task Format

- Converted `artifacts` from an invalid string to a valid top-level array.
- Corrected artifact path declaration.
- Updated `task.toml` to match Harbor TB2 requirements.

### 2. Environment

- Replaced non-reproducible environment configuration.
- Removed leaked solution artifacts from the build context.
- Ensured deterministic task execution.

### 3. Verifier

- Replaced gameable existence-only validation.
- Added strict validation of:
  - `total_requests`
  - `unique_ips`
  - `top_path`
- Added proper verifier outputs.

### 4. Instructions

- Rewrote `instruction.md`.
- Added numbered success criteria.
- Aligned every verifier test with a documented requirement.

## Repository Structure

```text
.
├── README.md
├── task.toml
├── instruction.md
├── environment
│   ├── Dockerfile
│   └── access.log
└── tests
    ├── test_outputs.py
    └── test.sh
```

## Validation Strategy

The corrected verifier validates:

1. `report.json` exists.
2. `total_requests` equals the expected value.
3. `unique_ips` equals the expected value.
4. `top_path` equals the expected value.

This prevents incorrect solutions from passing by merely creating an output file.

## Assessment Summary

The task was repaired across four key areas:

- **Format** – Harbor TB2 compliance.
- **Environment** – Reproducible and secure execution.
- **Verifier** – Accurate outcome-based validation.
- **Instructions** – Clear, testable, and aligned with verification.

## Repository

Assessment submission repository:

https://github.com/YogeshKumar805/dynamo-log-report-harbor-fix

## Author

**Yogesh Kumar**

- GitHub: https://github.com/YogeshKumar805
- LinkedIn: https://www.linkedin.com/in/yogesh-kumar-911ba0252/
