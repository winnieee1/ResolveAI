# ResolveAI – Software Testing & QA Report

## 1. Project Overview

**Project Name:** ResolveAI – AI-Powered IT Helpdesk & Ticket Automation System

**Testing Framework:** Pytest

**Programming Language:** Python 3.14.5

**Backend Framework:** Flask

**Database:** MySQL (Development) / SQLite (Automated Testing)

**Machine Learning:** Scikit-learn

## 2. Testing Objectives

The purpose of testing was to verify the functionality, reliability, and access control of the ResolveAI system.

The testing activities focused on:

- Verifying user registration and authentication.
- Testing Role-Based Access Control (RBAC).
- Validating ticket submission and management.
- Verifying AI-based ticket category classification.
- Testing rule-based priority prediction.
- Evaluating similar ticket recommendations.
- Checking automatic support team assignment.
- Verifying ticket status updates.

## 3. Testing Environment

| Component | Configuration |
|---|---|
| Operating System | Windows |
| Python | 3.14.5 |
| Backend | Flask 3.1.3 |
| Database | SQLite (automated tests) |
| Testing Framework | Pytest 9.2.0 |
| ML Library | Scikit-learn |
| ORM | Flask-SQLAlchemy |

## 4. Automated Testing Results

A total of 34 automated test cases were executed using Pytest.

| Test Module | Test Cases | Passed | Failed |
|---|---:|---:|---:|
| Authentication & RBAC | 9 | 9 | 0 |
| Ticket Management | 10 | 10 | 0 |
| AI Category Classification | 4 | 4 | 0 |
| Priority Prediction | 8 | 8 | 0 |
| Similar Ticket Recommendation | 3 | 3 | 0 |
| **Total** | **34** | **34** | **0** |

**Overall Result: 34/34 test cases passed.**

No warnings were reported after the code cleanup.

## 5. Manual Testing Results

Manual testing was conducted through the web application using User and Agent accounts.

| Test Scenario | Expected Result | Actual Result |
|---|---|---|
| User submits a support ticket | Ticket is created successfully | Passed |
| AI category classification | Network issue is classified as Network | Passed |
| Priority prediction | WiFi connection issue is assigned Medium priority after rule update | Passed |
| Agent views assigned ticket | Agent can access the ticket details | Passed |
| Agent updates ticket status | Ticket status changes to Resolved | Passed |

## 6. Issues Identified and Improvements

Several issues were identified and addressed during development and testing.

**6.1 Incorrect Ticket Category Prediction**

Initially, a WiFi-related issue was incorrectly classified as Hardware. The training dataset was expanded from 40 to 80 examples, with 20 examples per category.

After retraining, the four selected classification test examples were correctly classified.

**6.2 Incorrect Priority Classification**

Some WiFi connection problems were initially assigned Low priority because the keyword matching rules did not cover certain expressions.

Additional keywords, including "cannot connect" and "keeps disconnecting", were added to the Medium priority rules.

A new ticket was subsequently submitted through the web application and correctly assigned Medium priority.

**6.3 Deprecated SQLAlchemy and Datetime Methods**

Deprecated datetime handling and the legacy `Query.get()` method were replaced with updated implementations.

This reduced the test warnings from 37 to zero.

## 7. Conclusion

The testing process successfully verified the main functionalities of ResolveAI. All 34 automated test cases passed, covering authentication, access control, ticket management, AI classification, priority prediction, and similar ticket recommendations.

Manual testing also confirmed that the main User and Agent ticket workflows functioned as expected.

The results demonstrate that the implemented system meets the expected functional requirements covered by the current test cases. Further evaluation using larger and more diverse datasets is recommended to assess the generalisation performance of the machine learning model.