# FakeStore API Automation Framework (Playwright + Python)

## Overview

This project is an API automation framework built using Playwright (API testing) and Python (Pytest) for validating FakeStore API.

It focuses on Cart CRUD operations along with authentication, schema validation, data-driven testing, and contract (snapshot) testing.

---

## Tech Stack

- Python
- Playwright (API Testing)
- Pytest
- JSONSchema (Schema Validation)
- pytest-html (Reporting)

---

## Why Playwright for API Testing

- Unified framework for UI and API automation
- Built-in request context without external HTTP clients
- Fast and reliable execution
- Easy integration with CI pipelines
- Strong debugging and traceability support

---

## Framework Architecture

The framework follows a layered architecture:

- API Layer: Handles API interactions (Auth, Cart APIs)
- Test Layer: Contains all test cases
- Schema Layer: Validates API response structure
- Snapshot Layer: Used for contract testing
- Utils Layer: Configuration and reusable utilities

---

## Project Structure
