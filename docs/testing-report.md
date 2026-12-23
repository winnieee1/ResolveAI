# ResolveAI – Software Testing & QA Report

## 1. Testing Overview

The purpose of this testing phase is to evaluate the functionality, reliability, and security of the ResolveAI IT Helpdesk Ticketing System.

Testing focuses on authentication, ticket management, AI functionality, agent operations, dashboard features, and access control.

## 2. Testing Environment

| Component | Technology |
|---|---|
| Operating System | Windows |
| Backend | Python Flask |
| Frontend | HTML, CSS, JavaScript, Bootstrap 5 |
| Database | MySQL |
| Machine Learning | Scikit-learn |
| Browser | Google Chrome |
| Testing Framework | Pytest |

## 3. Functional Testing Results

| Test Category | Test Coverage | Result |
|---|---|---|
| Authentication | Registration, login, logout, invalid login | Pass |
| User Ticket Management | Ticket submission, input validation, ticket listing | Pass |
| AI Functionality | Category prediction, priority prediction, similar ticket recommendations | Pass |
| Agent Functionality | View assigned tickets, ticket details, status updates | Pass |
| Dashboard | Statistics and chart display | Pass |

All five functional testing categories were completed successfully based on the performed tests.

## 4. Security Testing Results

| Test ID | Test Case | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC-SEC-01 | Role-Based Access Control | Users cannot access agent-only pages. | Access was denied. | Pass |
| TC-SEC-02 | Unauthorized Ticket Access | Agents cannot access tickets belonging to other support teams. | Access was denied. | Pass |
| TC-SEC-03 | Invalid Status Update | Backend rejects unsupported ticket statuses. | Backend validation is implemented but was not manually tested. | Not Tested |

### Security Implementation

The system implements role-based access control to restrict access according to user roles.

Ticket access is also restricted based on the agent's assigned support team.

Additionally, backend validation ensures that only the following ticket statuses are accepted:

- Open
- In Progress
- Resolved

Unsupported status values are rejected before database updates.

## 5. Overall Testing Summary

| Testing Category | Result |
|---|---|
| Functional Testing | Completed |
| Security Testing | Partially Completed |
| Total Testing Phases | 6 |
| Completed Phases | 5 |
| Partially Tested Phases | 1 |

The functional testing results indicate that the main features of ResolveAI operate as expected.

Security testing also confirmed that role-based access restrictions and ticket ownership restrictions work correctly. However, manual testing of invalid ticket status submissions remains outstanding.

## 6. Known Limitations

1. The invalid ticket status validation has been implemented in the backend but has not undergone manual security testing.
2. The machine learning classifier uses a relatively small training dataset, which may limit its generalisation performance.
3. AI predictions should be further evaluated using a larger and more diverse dataset.

## 7. Conclusion

Overall, the testing process indicates that ResolveAI's core functionalities are working as intended. Authentication, ticket management, AI-powered features, agent operations, and dashboard functionalities have been tested successfully. Security controls have also been partially validated, with additional testing recommended for invalid status submissions.

