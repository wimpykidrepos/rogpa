
# Rogpa

**An AI-powered front-desk assistant for small businesses.**

Rogpa is a web-based AI assistant designed to help small businesses handle customer interactions, answer frequently asked questions, manage appointments, and coordinate support requests.

The system uses business-provided documents and configured business information as its knowledge source. It aims to provide grounded answers, cite relevant sources, and hand off uncertain or unsupported requests to human staff.

> **Project status:** Initial development — repository foundation.

## Objectives

- Answer customer questions using business-approved information.
- Provide source citations for knowledge-based answers.
- Support appointment booking, rescheduling, and cancellation.
- Require explicit customer confirmation before executing booking changes.
- Create and manage customer support tickets.
- Enable human handoff when AI assistance is insufficient.
- Provide staff and owner dashboards.
- Track conversations and evaluate assistant performance.

## Planned Technology Stack

| Component | Technology |
|---|---|
| Frontend | Next.js, TypeScript |
| Backend API | Python, FastAPI |
| Agent orchestration | LangGraph |
| Database | PostgreSQL, pgvector |
| Document processing | Python |
| Observability | Langfuse |
| Testing | pytest |
| Containerization | Docker Compose |
| Version control | Git, GitHub |

Technology choices may be refined during implementation and documented as engineering decisions.

## Architecture Overview

Rogpa is planned as a modular application consisting of:

1. **Web Client** — customer chat interface and staff/owner dashboard.
2. **API Server** — authentication, validation, rate limiting, and application endpoints.
3. **AI Agent** — retrieval, response generation, and controlled tool execution.
4. **Background Worker** — document processing and indexing.
5. **Database** — application data and vector-based knowledge retrieval.
6. **Observability** — traces, evaluation, and performance monitoring.

## Project Structure

```text
rogpa/
├── .github/
├── apps/
│   └── web/
├── docs/
│   ├── requirements/
│   ├── architecture/
│   ├── testing/
│   ├── daily-logs/
│   └── meetings/
├── evaluation/
│   ├── datasets/
│   └── reports/
├── infrastructure/
│   └── docker/
├── packages/
│   └── shared/
├── services/
│   ├── api/
│   ├── agent/
│   └── worker/
├── tests/
│   ├── unit/
│   ├── integration/
│   └── system/
├── .env.example
├── .gitignore
└── README.md
```

## Getting Started

### Prerequisites

The development environment is being prepared with:

- Git
- Python 3.11+
- Node.js LTS
- Docker Desktop with WSL 2
- VS Code

### Local Setup

The application setup instructions will be added as the frontend, backend, and infrastructure components are implemented.

For now, clone the repository:

```bash
git clone https://github.com/adityandandia/rogpa.git
cd rogpa
```

## Documentation

Project documentation is maintained in the `docs/` directory.

- Software Requirements Specification
- Software Architecture and Design Specification
- Test Plan
- Requirements Traceability Matrix
- Daily Engineering Logs

## Development Approach

Rogpa is being developed using a structured software engineering lifecycle:

1. Project initiation and planning
2. Requirements engineering
3. System analysis and design
4. Implementation
5. Verification and validation
6. Deployment
7. Maintenance

Development work is tracked through GitHub issues, branches, commits, and pull requests.

## Security

- Secrets must never be committed to version control.
- API inputs must be validated.
- Role-based access control will protect staff and owner functionality.
- AI-generated actions must not execute without explicit confirmation.
- Customer information must be handled securely.

## Scope

The initial release targets a single business deployment, English-language interactions, and a web-based customer interface.

Voice interactions, payments, and third-party messaging integrations are outside the initial release scope.

## License

License to be determined.
```
