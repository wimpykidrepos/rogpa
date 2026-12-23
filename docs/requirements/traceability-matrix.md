
# Rogpa — Requirements Traceability Matrix

**Document ID:** RTM-RG-001  
**Version:** 1.0  
**Date:** 23 December 2026  
**Related documents:**
- Rogpa Software Requirements Specification v1.0
- Rogpa Software Architecture and Design Specification v1.0
- Rogpa IEEE 829 Test Plan TP-RG-001 v1.0

## 1. Purpose

This matrix establishes traceability between Rogpa's requirements, architecture components, and planned verification activities.

It will be updated throughout development to track implementation and test status.

## 2. Functional Requirements

| Requirement | Architecture component | Test case(s) | Implementation status | Test status |
|---|---|---|---|---|
| FR-01 to FR-03 — Authentication, roles and sessions | API server | TC-01 to TC-04 | Not started | Not run |
| FR-04 to FR-06 — Document upload, indexing and deletion | Ingestion worker, database | TC-05 to TC-07 | Not started | Not run |
| FR-07 to FR-10 — Chat, grounded answers, citations and handoff | Agent, web client | TC-08, TC-09 | Not started | Not run |
| FR-11 to FR-15 — Appointment booking and management | Tool layer, API, database | TC-10 to TC-14 | Not started | Not run |
| FR-16 to FR-18 — Tickets, human handoff and staff queue | Agent, API, staff interface | TC-15 to TC-17 | Not started | Not run |
| FR-19 — Owner staff management | API server, owner interface | TC-03, TC-18 | Not started | Not run |
| FR-20 — Conversation tracing | Tracing, agent | TC-19 | Not started | Not run |
| FR-21 — Evaluation command and reporting | Evaluation suite | TC-20 | Not started | Not run |
| FR-22 — Owner dashboard | Web client, API, database | TC-18 | Not started | Not run |
| FR-23 — LLM timeout and fallback | API server, web client | TC-21 | Not started | Not run |
| FR-24 — New conversation without previous context | Agent, web client | TC-21 | Not started | Not run |

## 3. Non-Functional Requirements

| Requirement | Architecture component | Verification | Implementation status | Test status |
|---|---|---|---|---|
| NFR-01 — First response latency | Agent, API | TC-28 | Not started | Not run |
| NFR-02 — Page load performance | Web client | TC-28 | Not started | Not run |
| NFR-03 — Answer accuracy of at least 90% | Retrieval, evaluation suite | TC-20 | Not started | Not run |
| NFR-04 — Routing/tool accuracy of at least 95% | Agent, evaluation suite | TC-20 | Not started | Not run |
| NFR-05 — Zero unconfirmed database writes | Proposal and confirmation flow | TC-11, TC-20 | Not started | Not run |
| NFR-06 — 99% monthly availability | Whole system | Monthly uptime monitoring | Not started | Not run |
| NFR-07 — Average LLM cost target of US$0.02 per conversation | Agent, tracing | TC-20 | Not started | Not run |
| NFR-08 — At least 70% unit test coverage | Test suite, CI | CI coverage report | Not started | Not run |
| NFR-09 — Browser and responsive compatibility | Web client | TC-29 | Not started | Not run |
| NFR-10 — One-command Windows deployment | Docker Compose | Deployment inspection | Not started | Not run |
| NFR-11 — Provider replacement through adapter/configuration | LLM adapter | Provider swap inspection and TC-20 | Not started | Not run |
| NFR-12 — Usability: 9/10 users book unaided within 3 minutes | Web client, booking flow | TC-30 | Not started | Not run |

## 4. Security Requirements

| Requirement | Architecture component | Test case(s) | Implementation status | Test status |
|---|---|---|---|---|
| SEC-01 — Password policy and Argon2 hashing | API, authentication | TC-01 | Not started | Not run |
| SEC-02 — Account lockout | API, authentication | TC-02 | Not started | Not run |
| SEC-03 — TLS 1.2 or later | Reverse proxy, deployment | TC-22 | Not started | Not run |
| SEC-04 — Role-based endpoint protection | API, authorization | TC-03 | Not started | Not run |
| SEC-05 — Prompt injection protection | Agent, retrieval | TC-23 | Not started | Not run |
| SEC-06 — Input validation, parameterized SQL and output encoding | API, tool layer | TC-24 | Not started | Not run |
| SEC-07 — Booking reference and contact verification | Booking service | TC-14 | Not started | Not run |
| SEC-08 — Rate limiting and LLM spend cap | API, agent | TC-25 | Not started | Not run |
| SEC-09 — Audit logging and retention | API, database | TC-26 | Not started | Not run |
| SEC-10 — Personal data minimization and redaction | API, tracing, database | TC-26 | Not started | Not run |
| SEC-11 — No secrets in source repository | Repository, CI | TC-27 | Not started | Not run |
| SEC-12 — Upload type and size validation | Ingestion worker, API | TC-05, TC-27 | Not started | Not run |

## 5. Business Rules

| Rule | Description | Verification |
|---|---|---|
| BR-1 | The assistant must not promise refunds, discounts or exceptions; these requests go to staff. | Functional inspection and evaluation |
| BR-2 | A service slot holds one booking unless its configured capacity is higher. | Booking integration tests |

## 6. Traceability Status

| Measure | Initial status |
|---|---|
| Functional requirements | 24 identified |
| Non-functional requirements | 12 identified |
| Security requirements | 12 identified |
| Business rules | 2 identified |
| Functional test cases | TC-04 to TC-21 |
| Total planned test cases | 30 |
| Implemented requirements | 0 |
| Executed test cases | 0 |

**Note:** Requirements are grouped where the architecture and test plan verify them together. The individual requirement definitions remain authoritative in the SRS.

## 7. Maintenance

This matrix shall be updated whenever:
- A requirement is implemented.
- A requirement changes or is removed.
- A test case is added, modified or executed.
- An architecture decision changes requirement coverage.

No requirement shall be marked complete solely because code exists. Verification evidence is also required.
