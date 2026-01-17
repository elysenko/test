# Risk Assessment

**Session:** 20260116-232917
**Extracted:** 2026-01-16T23:41:42Z

---

## Risk Summary

| ID | Risk | Category | Severity | Status |
|----|------|----------|----------|--------|
| R-001 | Same-day timeline unrealistic | Timeline | HIGH | Active |
| R-002 | CSV format variability | Technical | MEDIUM | Active |
| R-003 | AI categorization inaccuracy | Technical | LOW | Accepted |
| R-004 | OpenAI API dependency | Integration | MEDIUM | Active |
| R-005 | Household joining mechanism unclear | Technical | MEDIUM | Active |
| R-006 | OpenAI API costs | Business | LOW | Active |

---

## Detailed Risk Analysis

### R-001: Same-Day Timeline Unrealistic

| Field | Value |
|-------|-------|
| **Risk** | Building a full web app with auth, file upload, AI integration in one day is extremely aggressive |
| **Category** | Timeline |
| **Likelihood** | HIGH |
| **Impact** | HIGH |
| **Severity** | HIGH |
| **Triggers** | User stated "today" as deadline (line 36) |
| **Early Warning Signs** | Features taking longer than expected, scope creep |
| **Mitigation** | - Strict MVP scope<br>- Use boilerplate/templates<br>- Cut features if needed<br>- Consider phased delivery |
| **Contingency** | Deliver core functionality (upload + categorize + compare) without auth as v0.1, add auth in v0.2 |
| **Owner** | Developer |

---

### R-002: CSV Format Variability

| Field | Value |
|-------|-------|
| **Risk** | Different banks export CSV in different formats. Column names, date formats, amount formats vary. |
| **Category** | Technical |
| **Likelihood** | HIGH |
| **Impact** | MEDIUM |
| **Severity** | MEDIUM |
| **Triggers** | User uploads CSV from bank (line 44) |
| **Early Warning Signs** | Parse errors, missing data, wrong columns |
| **Mitigation** | - Start with user's specific bank format<br>- Build flexible parser with column mapping<br>- Allow user to specify which columns are date/description/amount |
| **Contingency** | Manual column mapping UI if auto-detection fails |
| **Owner** | Developer |

---

### R-003: AI Categorization Inaccuracy

| Field | Value |
|-------|-------|
| **Risk** | AI may miscategorize some transactions |
| **Category** | Technical |
| **Likelihood** | MEDIUM |
| **Impact** | LOW |
| **Severity** | LOW (ACCEPTED) |
| **Triggers** | Every transaction categorization |
| **Early Warning Signs** | User complains about wrong categories |
| **Mitigation** | - Use clear category definitions in prompt<br>- Default to "Other" for uncertain cases |
| **Contingency** | User explicitly accepted "close enough is fine" (line 56) |
| **Owner** | N/A - Accepted |

---

### R-004: OpenAI API Dependency

| Field | Value |
|-------|-------|
| **Risk** | App depends on external OpenAI API. If API is down, slow, or changes, categorization fails. |
| **Category** | Integration |
| **Likelihood** | LOW |
| **Impact** | HIGH |
| **Severity** | MEDIUM |
| **Triggers** | OpenAI outage, API changes, rate limiting |
| **Early Warning Signs** | Slow responses, error rates increasing |
| **Mitigation** | - Implement timeout and retry logic<br>- Cache categorization results for same descriptions<br>- Fallback to "Other" category |
| **Contingency** | Build simple rule-based fallback (keyword matching) |
| **Owner** | Developer |

---

### R-005: Household Joining Mechanism Unclear

| Field | Value |
|-------|-------|
| **Risk** | How does the wife join the same household? Invite code? Email link? Magic link? Not specified. |
| **Category** | Technical |
| **Likelihood** | HIGH |
| **Impact** | MEDIUM |
| **Severity** | MEDIUM |
| **Triggers** | Second user needs to access same household |
| **Early Warning Signs** | N/A - Design gap |
| **Mitigation** | - Simple approach: first user creates household, gets code to share<br>- Second user enters code during registration |
| **Contingency** | Manual database linking for MVP (2 users only) |
| **Owner** | Developer |

---

### R-006: OpenAI API Costs

| Field | Value |
|-------|-------|
| **Risk** | Ongoing API costs for categorization. Could add up with heavy usage or if scaling. |
| **Category** | Business |
| **Likelihood** | MEDIUM |
| **Impact** | LOW |
| **Severity** | LOW |
| **Triggers** | Monthly transaction uploads |
| **Early Warning Signs** | API bills increasing |
| **Mitigation** | - Batch transactions in single API call<br>- Use GPT-3.5-turbo (cheaper) vs GPT-4<br>- Cache results for repeated merchants |
| **Contingency** | Switch to rule-based system if costs become issue |
| **Owner** | Developer |

---

## Risk Matrix

```
                    IMPACT
                    Low      Medium    High
            ┌────────┬─────────┬─────────┐
      High  │        │ R-002   │ R-001   │
            │        │ R-005   │         │
LIKELIHOOD  ├────────┼─────────┼─────────┤
    Medium  │ R-003  │ R-004   │         │
            │ R-006  │         │         │
            ├────────┼─────────┼─────────┤
      Low   │        │         │         │
            │        │         │         │
            └────────┴─────────┴─────────┘
```

---

## Mitigation Priority

| Priority | Risk | Action |
|----------|------|--------|
| 1 | R-001 (Timeline) | Define strict MVP, use templates, cut scope if needed |
| 2 | R-002 (CSV Format) | Get sample CSV from user first, build parser for that format |
| 3 | R-005 (Household Join) | Implement simple invite code mechanism |
| 4 | R-004 (OpenAI Dependency) | Add error handling and fallback |
| 5 | R-006 (Costs) | Use cheaper model, batch requests |
| N/A | R-003 (Accuracy) | Accepted - no action needed |

---

## Risks NOT Present

Based on conversation, these common risks are NOT applicable:

| Risk | Why Not Applicable |
|------|-------------------|
| Compliance (GDPR, PCI) | Personal use, not storing card numbers |
| Scale issues | 2 users, monthly usage |
| Data migration | New app, no existing data |
| Multi-tenancy complexity | Single household for MVP |
| Historical data integrity | "Fresh check each month" - no history needed |
