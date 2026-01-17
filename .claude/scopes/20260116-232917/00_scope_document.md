# Scope Document: Personal Finance Tracker

**Version:** 1.0
**Created:** 2026-01-16T23:41:42Z
**Source:** .claude/interrogations/20260116-232917/conversation.md
**Status:** Draft - Pending Review

---

## 1. Executive Overview

### 1.1 Project Vision

Build a simple web-based personal finance tracker that helps a household (2 users) track their spending against budget goals by category, with AI-powered transaction categorization.

### 1.2 Business Problem

The user and their wife struggle to stick to their budget. They need visibility into their spending by category compared to their goals. Manual tracking is tedious, so automated categorization is essential.

**Impact of not solving:** Continued difficulty managing household finances, overspending in categories, no clear picture of where money goes.

### 1.3 Success Criteria

| Criterion | Metric | Target |
|-----------|--------|--------|
| Budget adherence | Users stick to budget | Yes/No (qualitative) |
| Usability | Both users can complete monthly check | < 5 minutes |
| Accuracy | Categorization is "close enough" | User satisfaction |

### 1.4 Scope Boundaries

**In Scope:**
- User authentication (separate logins)
- Shared household budget
- Budget goal setup by category
- CSV transaction upload
- AI auto-categorization
- Spending vs budget comparison (simple list)

**Out of Scope:**
- Historical tracking / month-over-month trends
- Manual category corrections
- Charts and graphs
- Mobile app / desktop app
- Bank API integrations (Plaid, etc.)

**Deferred (Future):**
- Scale "to the world" (multi-tenant SaaS)
- Additional visualization options
- Multiple bank format support

---

## 2. Stakeholder Context

### 2.1 User Types/Personas

| Persona | Description | Primary Goals |
|---------|-------------|---------------|
| Primary User | Husband, initiates budget setup | Set goals, upload transactions, check spending |
| Secondary User | Wife, joins household | Upload transactions, check spending |

### 2.2 Key Concerns

- **Simplicity:** "simple list is fine" - no complexity desired
- **Speed:** Needs to work "today" - aggressive timeline
- **Accuracy tolerance:** "close enough is fine" for categorization
- **Shared access:** Both users need to see same data

---

## 3. Functional Requirements

### 3.1 Feature Catalog

| ID | Feature | Priority | Complexity |
|----|---------|----------|------------|
| F-001 | User Authentication | Must Have | Medium |
| F-002 | Shared Household Budget | Must Have | Medium |
| F-003 | Budget Goal Setup | Must Have | Low |
| F-004 | CSV Transaction Upload | Must Have | Medium |
| F-005 | AI Transaction Categorization | Must Have | Medium |
| F-006 | Spending vs Budget Comparison | Must Have | Low |

**Details:** See [01_features.md](./01_features.md)

### 3.2 User Journeys

| ID | User Type | Goal | Steps |
|----|-----------|------|-------|
| J-001 | New User | Initial setup | Register → Create Household → Set Goals |
| J-002 | Existing User | Monthly check | Login → Upload CSV → View Comparison |
| J-003 | Spouse | Join household | Register → Join via code → Access budget |

**Details:** See [02_user_journeys.md](./02_user_journeys.md)

---

## 4. Non-Functional Requirements

### 4.1 Performance
- Page load: < 3 seconds
- CSV processing: < 10 seconds for 500 transactions
- API response: < 500ms

### 4.2 Security
- Email/password authentication with secure hashing
- HTTPS for all traffic
- JWT session management

### 4.3 Scalability
- MVP: 2 users, 1 household
- Future: "scale to the world" (architecture should not preclude)

### 4.4 Reliability
- 95% availability target
- Daily backups
- No data loss for current month

### 4.5 Compliance
- No specific compliance requirements for personal use MVP

**Details:** See [03_nfr_requirements.md](./03_nfr_requirements.md)

---

## 5. Technical Architecture

### 5.1 Technology Stack

| Layer | Technology |
|-------|------------|
| Frontend | React + TypeScript + Tailwind |
| Backend | Python + FastAPI |
| Database | PostgreSQL |
| AI | OpenAI API (GPT-3.5/4) |
| Hosting | Vercel + Railway |

### 5.2 Integration Requirements

| System | Purpose | Protocol |
|--------|---------|----------|
| OpenAI API | Transaction categorization | REST/HTTPS |

### 5.3 Key Architecture Decisions

| ADR | Decision | Rationale |
|-----|----------|-----------|
| ADR-001 | Use OpenAI for categorization | Fast to implement, high accuracy |
| ADR-002 | JWT authentication | Simple, stateless, scalable |
| ADR-003 | No historical data | User wants "fresh check each month" |

**Details:** See [04_technical_architecture.md](./04_technical_architecture.md)

---

## 6. Project Constraints

### 6.1 Timeline
- **Deadline:** Today (same day)
- **Flexibility:** Aggressive - may need to phase delivery

### 6.2 Budget
- No budget constraints specified
- OpenAI API costs: ~$0.01/transaction batch

### 6.3 Resources
- Single developer implied
- No team constraints specified

### 6.4 Technical Constraints
- Web browser only
- No specific tech stack requirements

---

## 7. Risk Assessment

| ID | Risk | Severity | Mitigation |
|----|------|----------|------------|
| R-001 | Same-day timeline unrealistic | HIGH | Strict MVP, use templates |
| R-002 | CSV format variability | MEDIUM | Flexible parser, get sample first |
| R-003 | AI categorization inaccuracy | LOW | Accepted by user |
| R-004 | OpenAI API dependency | MEDIUM | Error handling, fallback to "Other" |
| R-005 | Household join mechanism unclear | MEDIUM | Use invite code |
| R-006 | API costs | LOW | Use cheaper model, batch requests |

**Details:** See [05_risk_assessment.md](./05_risk_assessment.md)

---

## 8. Unknowns and Decisions

### 8.1 Open Questions

| Question | Impact | Priority |
|----------|--------|----------|
| Do you have an OpenAI API key? | Blocks AI feature | Critical |
| Which bank / sample CSV format? | Parser may fail | High |
| Is invite code okay for spouse join? | Affects implementation | High |

### 8.2 Decisions Made

| Decision | Rationale | Source |
|----------|-----------|--------|
| AI categorization | User requested | Line 52 |
| No manual corrections | "Close enough is fine" | Line 56 |
| Simple list output | User preference | Line 64 |
| Monthly usage | User pattern | Line 84 |
| No historical data | "Fresh check each month" | Line 88 |

### 8.3 Assumptions

| Assumption | Risk if Wrong |
|------------|---------------|
| Budget goals are monthly | Calculations would be wrong |
| Standard bank CSV format | Parser might fail |
| User has OpenAI API access | Need alternative solution |

**Details:** See [06_gap_analysis.md](./06_gap_analysis.md)

---

## 9. Traceability

### Feature-Journey Matrix

| Feature | J-001 | J-002 | J-003 |
|---------|-------|-------|-------|
| F-001 Auth | ✓ | ✓ | ✓ |
| F-002 Household | ✓ | | ✓ |
| F-003 Budget Goals | ✓ | | |
| F-004 CSV Upload | | ✓ | |
| F-005 AI Categorization | | ✓ | |
| F-006 Comparison | | ✓ | |

### Requirements Source Attribution

| Requirement | Conversation Reference |
|-------------|------------------------|
| Separate logins | Line 92 |
| Shared household | Line 96 |
| CSV upload | Line 44 |
| AI categorization | Line 52 |
| Simple list | Line 64 |
| Web browser | Line 68 |
| Monthly usage | Line 84 |
| No history | Line 88 |

---

## 10. Next Steps

1. **Review this document** with stakeholder
2. **Resolve critical gaps:**
   - Confirm OpenAI API key availability
   - Get sample CSV or bank name
3. **Build application** - Given the "today" timeline, proceed with:
   - Use suggested defaults for gaps
   - Build strict MVP (may skip auth for v0.1)
   - Iterate based on feedback

---

## Appendix

### A. Glossary

| Term | Definition |
|------|------------|
| Household | Shared budget unit containing users and goals |
| Budget Goal | Target spending amount for a category |
| Transaction | Single financial transaction from bank CSV |
| Category | Classification bucket (Groceries, Dining Out, etc.) |

### B. Default Categories

1. Groceries
2. Dining Out
3. Transportation
4. Shopping
5. Entertainment
6. Bills/Utilities
7. Other

### C. File References

| File | Contents |
|------|----------|
| 00_scope_document.md | This file - comprehensive scope |
| 01_features.md | Detailed feature catalog |
| 02_user_journeys.md | User journey mappings |
| 03_nfr_requirements.md | Non-functional requirements |
| 04_technical_architecture.md | Tech stack and architecture |
| 05_risk_assessment.md | Risk analysis |
| 06_gap_analysis.md | Gaps and questions |

### D. Sign-off

| Stakeholder | Role | Date | Signature |
|-------------|------|------|-----------|
| User | Product Owner | | |
| Developer | Technical Lead | | |
