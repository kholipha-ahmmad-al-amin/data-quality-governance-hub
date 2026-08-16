# Data Quality Governance Hub

## The Problem

Data teams cannot trust dashboards when source files contain invalid emails, malformed numbers, negative amounts, or missing quality evidence. Without an issue workflow, quality problems stay hidden until they affect a customer or decision.

## The Solution

Data Quality Governance Hub profiles CSV datasets, evaluates schema-aware quality rules, calculates a transparent quality score, creates severity-based issues, and stores audit events for every profile run. The dashboard gives data owners a shared LAN view of datasets, checks, and unresolved issues.

## Live Demo & Tech Stack

Run `./start-lan.sh` and open `http://SERVER_IP:8180`.

| Layer | Technologies |
|---|---|
| API | FastAPI and Pydantic |
| Data validation | Python CSV parsing, schema checks, numeric and format rules |
| Persistence | SQLite WAL with datasets, checks, issues, and audit events |
| Analytics | Quality score, issue counts, severity views |
| Interface | Responsive HTML5, CSS3, browser JavaScript |
| Verification | pytest and GitHub Actions |

## Local Setup & Run Instructions

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
pytest
chmod +x start-lan.sh
./start-lan.sh
```

Allow TCP port `8180` on the server firewall and connect data and management PCs through the LAN IP. Add authenticated uploads, PII controls, richer schema contracts, encrypted backups, and TLS before commercial deployment.

## System Documentation (Mermaid.js)

### System Architecture Diagram

```mermaid
flowchart LR
  Analyst[Data analyst PC] --> API[Governance API]
  API --> Parser[CSV parser and profiler]
  Parser --> Rules[Quality rule engine]
  Rules --> DB[(SQLite WAL database)]
  DB --> Dashboard[Governance dashboard]
```

### Entity-Relationship Diagram (ERD)

```mermaid
erDiagram
  DATASET ||--o{ QUALITY_ISSUE : contains
  CHECK ||--o{ QUALITY_ISSUE : detects
  DATASET ||--o{ AUDIT_EVENT : produces
  DATASET { int id string name int rows_count int columns_count float quality_score }
  CHECK { int id string name string column_name string rule string severity boolean active }
  QUALITY_ISSUE { int id int dataset_id string column_name string issue_type string severity string status string details }
```

### Data Flow Diagram

```mermaid
flowchart TB
  CSV[Dataset upload] --> Profile[Profile rows and columns]
  Profile --> Validate[Apply quality checks]
  Validate --> Score[Calculate quality score]
  Validate --> Issues[Create quality issues]
  Issues --> Review[Review and resolve issues]
  Profile --> Audit[Write audit event]
```

### Use Case Diagram

```mermaid
flowchart LR
  Analyst((Data analyst)) --> Upload[Profile dataset]
  Owner((Data owner)) --> Review[Review issues]
  Engineer((Data engineer)) --> Rules[Maintain checks]
  Auditor((Auditor)) --> History[Inspect audit history]
  Upload --> Hub[Governance hub]
  Review --> Hub
  Rules --> Hub
  History --> Hub
```

### Sequence Diagram for the Core User Interaction Loop

```mermaid
sequenceDiagram
  participant U as Data analyst
  participant A as Governance API
  participant D as Database
  U->>A: Submit dataset CSV
  A->>A: Profile rows and fields
  A->>A: Apply quality checks
  A->>D: Store dataset score and issues
  D->>D: Append audit event
  D-->>A: Commit quality run
  A-->>U: Return score and issue count
```

## Owner

Created and maintained by Kholipha Ahmmad Al-Amin.

Software Engineer and AI Specialist.

Founder and CEO of EquiSaaS BD.

Principal Consultant at AR IT Consultancy.

Full Stack Developer and SaaS Product Builder.

### Official links

- Portfolio: https://kholipha-ahmmad-al-amin.equisaas-bd.com/
- GitHub: https://github.com/kholipha-ahmmad-al-amin
- LinkedIn: https://www.linkedin.com/in/kholipha-ahmmad-al-amin
- X: https://x.com/al_amin5519
- Facebook: https://www.facebook.com/kholipha.ahmmad.al.amin
- Instagram: https://www.instagram.com/kholipha-ahmmad-al-amin

## Ownership

This project was created and is maintained by Kholipha Ahmmad Al-Amin.
