# Technical Architecture

**Session:** 20260116-232917
**Extracted:** 2026-01-16T23:41:42Z

---

## Technology Stack Recommendations

Given the requirements (web app, AI categorization, simple MVP, needs to work today), here is the recommended stack:

| Layer | Technology | Rationale | Alternatives |
|-------|------------|-----------|--------------|
| **Frontend** | React + TypeScript | Fast development, component-based, widely supported | Vue.js, Angular, Svelte |
| **Styling** | Tailwind CSS | Rapid UI development, utility-first | CSS Modules, Styled Components |
| **Backend** | Python + FastAPI | Quick to develop, excellent for AI integration | Node.js/Express, Django |
| **Database** | PostgreSQL | Reliable, supports JSON, good for financial data | SQLite (simpler), MySQL |
| **AI/LLM** | OpenAI API (GPT-4) | Best-in-class categorization, simple API | Claude API, local LLM, rule-based |
| **Authentication** | Simple JWT | Fast to implement, stateless | Session-based, Auth0, Clerk |
| **Hosting** | Vercel (frontend) + Railway/Render (backend) | Quick deployment, free tiers | AWS, DigitalOcean, Fly.io |

**Note:** No technology constraints were specified in the conversation ("nope" - line 28).

---

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        Web Browser                               │
│                     (React Frontend)                             │
└─────────────────────────────┬───────────────────────────────────┘
                              │ HTTPS
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                      API Gateway                                 │
│                   (FastAPI Backend)                              │
├─────────────────────────────────────────────────────────────────┤
│  Auth        │  Budget       │  Transaction   │  Comparison     │
│  Service     │  Service      │  Service       │  Service        │
│              │               │                │                 │
│  - Register  │  - Create     │  - Upload CSV  │  - Calculate    │
│  - Login     │  - Update     │  - Parse       │  - Format       │
│  - JWT       │  - Get Goals  │  - Categorize  │  - Return List  │
└──────────────┴───────────────┴────────────────┴─────────────────┘
                              │
              ┌───────────────┴───────────────┐
              ▼                               ▼
┌─────────────────────┐           ┌─────────────────────┐
│     PostgreSQL      │           │    OpenAI API       │
│                     │           │                     │
│  - Users            │           │  - Categorization   │
│  - Households       │           │    prompts          │
│  - Budget Goals     │           │                     │
│  - Transactions     │           │                     │
└─────────────────────┘           └─────────────────────┘
```

---

## Data Model

### Entities

```
┌─────────────┐       ┌─────────────┐       ┌─────────────┐
│    User     │──────▶│  Household  │◀──────│ BudgetGoal  │
├─────────────┤  N:1  ├─────────────┤  1:N  ├─────────────┤
│ id          │       │ id          │       │ id          │
│ email       │       │ name        │       │ household_id│
│ password    │       │ created_at  │       │ category    │
│ household_id│       └─────────────┘       │ amount      │
│ created_at  │              │              │ created_at  │
└─────────────┘              │              └─────────────┘
                             │ 1:N
                             ▼
                    ┌─────────────────┐
                    │   Transaction   │
                    ├─────────────────┤
                    │ id              │
                    │ household_id    │
                    │ date            │
                    │ description     │
                    │ amount          │
                    │ category        │
                    │ uploaded_by     │
                    │ uploaded_at     │
                    └─────────────────┘
```

### Schema (PostgreSQL)

```sql
CREATE TABLE households (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(255),
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    household_id UUID REFERENCES households(id),
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE budget_goals (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    household_id UUID REFERENCES households(id) NOT NULL,
    category VARCHAR(100) NOT NULL,
    amount DECIMAL(10,2) NOT NULL,
    created_at TIMESTAMP DEFAULT NOW(),
    UNIQUE(household_id, category)
);

CREATE TABLE transactions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    household_id UUID REFERENCES households(id) NOT NULL,
    date DATE NOT NULL,
    description TEXT,
    amount DECIMAL(10,2) NOT NULL,
    category VARCHAR(100),
    uploaded_by UUID REFERENCES users(id),
    uploaded_at TIMESTAMP DEFAULT NOW()
);
```

---

## API Endpoints

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| POST | `/auth/register` | Create new user account | No |
| POST | `/auth/login` | Login, receive JWT | No |
| POST | `/households` | Create new household | Yes |
| POST | `/households/join` | Join existing household | Yes |
| GET | `/budget-goals` | Get household budget goals | Yes |
| POST | `/budget-goals` | Create budget goal | Yes |
| PUT | `/budget-goals/:id` | Update budget goal | Yes |
| POST | `/transactions/upload` | Upload CSV file | Yes |
| GET | `/comparison` | Get spending vs budget comparison | Yes |

---

## Integration Requirements

### OpenAI API (AI Categorization)

| Field | Value |
|-------|-------|
| **System** | OpenAI API |
| **Direction** | Outbound |
| **Protocol** | REST (HTTPS) |
| **Data Exchanged** | Transaction descriptions → Category assignments |
| **Authentication** | API Key |
| **Error Handling** | Fallback to "Other" category if API fails |

**Example Prompt:**
```
Categorize this transaction into one of these categories:
Groceries, Dining Out, Transportation, Shopping, Entertainment, Bills/Utilities, Other

Transaction: "WALMART GROCERY #1234"
Category:
```

---

## Feature-to-Component Mapping

| Feature | Frontend Components | API Endpoints | Database Tables |
|---------|---------------------|---------------|-----------------|
| F-001: Auth | LoginForm, RegisterForm | `/auth/*` | users |
| F-002: Shared Household | HouseholdSetup, JoinHousehold | `/households/*` | households, users |
| F-003: Budget Goals | BudgetGoalForm, BudgetGoalList | `/budget-goals/*` | budget_goals |
| F-004: CSV Upload | FileUpload, UploadProgress | `/transactions/upload` | transactions |
| F-005: AI Categorization | (backend only) | (internal) | transactions |
| F-006: Comparison | ComparisonList, CategoryRow | `/comparison` | budget_goals, transactions |

---

## Architecture Decision Records

### ADR-001: Use OpenAI API for Categorization

**Status:** Proposed

**Context:** Need to automatically categorize bank transactions into budget categories. Options include rule-based matching, local ML models, or cloud AI APIs.

**Decision:** Use OpenAI API (GPT-4 or GPT-3.5-turbo) for transaction categorization.

**Consequences:**
- (+) High accuracy with minimal development
- (+) Handles edge cases well
- (+) Fast to implement (same-day timeline)
- (-) Ongoing API costs (~$0.01 per transaction batch)
- (-) Dependency on external service
- (-) Privacy consideration: transaction data sent to OpenAI

---

### ADR-002: Stateless Architecture with JWT

**Status:** Proposed

**Context:** Need authentication for 2 users with separate logins sharing a household.

**Decision:** Use JWT tokens for stateless authentication.

**Consequences:**
- (+) Simple to implement
- (+) Scales easily
- (+) No session storage needed
- (-) Token revocation is harder
- (-) Slightly larger request payloads

---

### ADR-003: Fresh Data Per Session (No Historical Tracking)

**Status:** Proposed

**Context:** User stated "fresh check each month" - no need for historical data.

**Decision:** Store transactions for current period only. Previous uploads can be deleted or overwritten.

**Consequences:**
- (+) Simpler data model
- (+) Less storage needed
- (+) Easier to understand
- (-) No trend analysis possible
- (-) Cannot look back at previous months

---

## Deployment Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         Vercel                                   │
│                    (Static Frontend)                             │
│                                                                  │
│  - React build                                                   │
│  - CDN distributed                                               │
│  - Automatic HTTPS                                               │
└─────────────────────────────┬───────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                    Railway / Render                              │
│                    (Backend API)                                 │
│                                                                  │
│  - FastAPI container                                             │
│  - Auto-scaling                                                  │
│  - Environment variables for secrets                             │
└─────────────────────────────┬───────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                    Railway PostgreSQL                            │
│                    (Managed Database)                            │
│                                                                  │
│  - Automatic backups                                             │
│  - Connection pooling                                            │
└─────────────────────────────────────────────────────────────────┘
```

---

## Environment Variables

```bash
# Backend
DATABASE_URL=postgresql://user:pass@host:5432/dbname
JWT_SECRET=<random-secret>
OPENAI_API_KEY=<openai-key>

# Frontend
VITE_API_URL=https://api.budgettracker.example.com
```
