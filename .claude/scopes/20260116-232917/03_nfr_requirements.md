# Non-Functional Requirements

**Session:** 20260116-232917
**Extracted:** 2026-01-16T23:41:42Z

---

## Overview

These non-functional requirements are derived from the conversation context and standard expectations for a personal finance web application.

---

## NFR-001: Performance

| Requirement | Target | Rationale |
|-------------|--------|-----------|
| Page Load Time | < 3 seconds | Standard web app expectation |
| CSV Upload Processing | < 10 seconds for 500 transactions | Reasonable wait time for monthly upload |
| AI Categorization | < 5 seconds for batch | Included in upload processing time |
| API Response Time | < 500ms | Standard responsiveness |

**Notes:**
- This is a personal-use app with 2 users initially
- Performance at scale not a concern for MVP
- Monthly usage pattern means spikes are rare

---

## NFR-002: Security

| Requirement | Implementation | Priority |
|-------------|----------------|----------|
| Authentication | Email/password with secure hashing | Must Have |
| Session Management | Secure session tokens, reasonable expiry | Must Have |
| HTTPS | All traffic encrypted in transit | Must Have |
| Password Requirements | Minimum 8 characters | Should Have |
| Data Encryption at Rest | Encrypt sensitive financial data | Should Have |
| Audit Logging | Log authentication events | Could Have |

**Notes:**
- Financial data requires reasonable security even for personal use
- No explicit security requirements stated in conversation
- Standard security practices should be applied

---

## NFR-003: Scalability

| Requirement | Current | Future | Notes |
|-------------|---------|--------|-------|
| Concurrent Users | 2 | Unknown | "scale it to the world" mentioned as future goal |
| Data Volume | ~500 transactions/month | Unknown | Typical household transaction volume |
| Households | 1 | Many | MVP is single household |

**Notes:**
- "Me and my wife to use at first and then later maybe scale it to the world" (line 24)
- MVP should focus on 2-user scenario
- Architecture should not preclude future scaling but don't over-engineer

---

## NFR-004: Reliability & Availability

| Requirement | Target | Rationale |
|-------------|--------|-----------|
| Availability | 95% | Personal tool, some downtime acceptable |
| Data Durability | No data loss | Financial data must be preserved |
| Backup Frequency | Daily | Reasonable for monthly-use app |
| RTO | 24 hours | Not mission-critical |
| RPO | 24 hours | Daily backups sufficient |

**Notes:**
- Monthly usage pattern means brief downtime is tolerable
- "fresh check each month" (line 88) - no historical tracking needed
- Data from current month should not be lost

---

## NFR-005: Usability & Accessibility

| Requirement | Target | Notes |
|-------------|--------|-------|
| Browser Support | Modern browsers (Chrome, Firefox, Safari, Edge) | "web browser" (line 68) |
| Mobile Responsive | Yes | Assume users may access from phone |
| WCAG Compliance | Level A | Basic accessibility |
| UI Complexity | Simple, minimal | "simple list is fine" (line 64) |

**Notes:**
- User explicitly wants simplicity
- No charts/graphs needed - just lists
- Two users (husband/wife) - no complex accessibility needs stated

---

## NFR-006: Compliance

| Requirement | Applicability | Notes |
|-------------|---------------|-------|
| GDPR | Likely Not | Personal use, not EU-focused initially |
| PCI DSS | No | Not storing payment card data, only transaction history |
| HIPAA | No | Not health data |
| SOC 2 | No | Personal use |

**Notes:**
- No compliance requirements for personal use MVP
- If scaling "to the world", would need to revisit

---

## NFR-007: Maintainability

| Requirement | Target | Notes |
|-------------|--------|-------|
| Logging | Basic error logging | Debug issues when they occur |
| Monitoring | Basic uptime monitoring | Know if app is down |
| Deployment | Simple deployment process | Small team/solo developer |
| Documentation | Code comments, basic README | Maintainability for future |

**Notes:**
- Single developer or small team implied
- Keep infrastructure simple for MVP

---

## NFR-008: Data Integrity

| Requirement | Implementation | Notes |
|-------------|----------------|-------|
| Transaction Validation | Validate CSV format on upload | Prevent corrupt data |
| Budget Goal Validation | Positive numbers only | Prevent invalid goals |
| Categorization Fallback | "Other" category for unmatched | Always categorize everything |
| Data Consistency | Household totals always accurate | Spending sums match transactions |

**Notes:**
- "close enough is fine" (line 56) for categorization accuracy
- Data integrity for totals is still important

---

## NFR Checklist Summary

### Performance
- [x] Response time targets defined
- [x] Processing time for uploads defined
- [ ] Concurrent user capacity (not critical for 2 users)
- [ ] Throughput metrics (not applicable)

### Security
- [x] Authentication method defined
- [x] Session management approach
- [x] Data encryption requirements
- [ ] Audit logging (nice to have)

### Scalability
- [x] User growth noted (future: "scale to the world")
- [x] Current scope defined (2 users, 1 household)
- [ ] Detailed scaling plan (future concern)

### Reliability
- [x] Availability target set
- [x] Data durability requirement
- [x] Backup approach defined
- [x] RTO/RPO defined

### Usability
- [x] Browser support defined
- [x] Mobile responsive expected
- [x] UI simplicity confirmed
- [ ] WCAG level (basic A assumed)

### Compliance
- [x] Assessed - no requirements for MVP
- [ ] Future compliance (if scaling)

### Maintainability
- [x] Basic logging expected
- [x] Simple deployment approach
- [ ] Monitoring details

### Data Integrity
- [x] Validation rules defined
- [x] Categorization fallback defined
- [x] Consistency requirements noted
