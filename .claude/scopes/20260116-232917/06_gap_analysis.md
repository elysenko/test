# Gap Analysis

**Session:** 20260116-232917
**Extracted:** 2026-01-16T23:41:42Z

---

## Gap Summary

| ID | Gap | Type | Severity | Status |
|----|-----|------|----------|--------|
| GAP-001 | Household joining mechanism | Missing Information | High | Open |
| GAP-002 | CSV format specification | Missing Information | High | Open |
| GAP-003 | OpenAI API key availability | Missing Information | Critical | Open |
| GAP-004 | Budget goal time period | Ambiguity | Medium | Open |
| GAP-005 | Transaction date range | Missing Information | Medium | Open |
| GAP-006 | Negative amounts handling | Edge Case | Low | Open |

---

## Detailed Gap Analysis

### GAP-001: Household Joining Mechanism

| Field | Value |
|-------|-------|
| **Gap** | How does the second user (wife) join the existing household? No mechanism specified. |
| **Type** | Missing Information |
| **Affected** | F-002 (Shared Household), J-003 (Spouse Onboarding) |
| **Severity** | High |
| **Impact** | Cannot implement multi-user household without this |
| **Clarification Question** | How should the second household member join? Options: (A) Invite code shared by first user, (B) Email invite link, (C) Both register with same household name? |
| **Suggested Default** | Invite code - first user creates household and receives a code to share with spouse |

---

### GAP-002: CSV Format Specification

| Field | Value |
|-------|-------|
| **Gap** | Which bank is the CSV from? What columns/format does it have? |
| **Type** | Missing Information |
| **Affected** | F-004 (CSV Upload) |
| **Severity** | High |
| **Impact** | Parser may fail if format doesn't match expectations |
| **Clarification Question** | Can you share a sample CSV export from your bank (with sensitive data removed)? Or tell me which bank you use? |
| **Suggested Default** | Build flexible parser expecting columns: Date, Description, Amount. Allow column mapping if auto-detection fails. |

---

### GAP-003: OpenAI API Key Availability

| Field | Value |
|-------|-------|
| **Gap** | AI categorization requires OpenAI API key. Does user have one? |
| **Type** | Missing Information |
| **Affected** | F-005 (AI Categorization) |
| **Severity** | Critical |
| **Impact** | Cannot implement AI categorization without API access |
| **Clarification Question** | Do you have an OpenAI API key, or do you need me to guide you through getting one? |
| **Suggested Default** | Use OpenAI API. If user doesn't have key, provide signup instructions or fall back to Claude API if available. |

---

### GAP-004: Budget Goal Time Period

| Field | Value |
|-------|-------|
| **Gap** | Are budget goals always monthly? What about weekly or custom periods? |
| **Type** | Ambiguity |
| **Affected** | F-003 (Budget Goals), F-006 (Comparison) |
| **Severity** | Medium |
| **Impact** | Comparison calculations may not align with user expectations |
| **Clarification Question** | Are your budget goals always monthly, or do you sometimes think in weekly terms? |
| **Suggested Default** | Monthly only - user said "monthly" usage (line 84) and "$500/month" format was confirmed |

---

### GAP-005: Transaction Date Range

| Field | Value |
|-------|-------|
| **Gap** | When uploading transactions, should all transactions be included, or only current month? |
| **Type** | Missing Information |
| **Affected** | F-004 (CSV Upload), F-006 (Comparison) |
| **Severity** | Medium |
| **Impact** | Including old transactions could skew monthly comparison |
| **Clarification Question** | When you upload your CSV, should the app only count transactions from the current month, or include everything in the file? |
| **Suggested Default** | Filter to current month only. Bank exports often include more data than needed. |

---

### GAP-006: Negative Amounts Handling

| Field | Value |
|-------|-------|
| **Gap** | How are income/refunds (negative amounts or credits) handled? |
| **Type** | Edge Case |
| **Affected** | F-004 (CSV Upload), F-006 (Comparison) |
| **Severity** | Low |
| **Impact** | Refunds could reduce spending totals unexpectedly |
| **Clarification Question** | Should refunds/credits reduce your spending in that category, or should we ignore income/credits entirely? |
| **Suggested Default** | Include credits - they reduce spending in that category (e.g., returning an item reduces Shopping spend) |

---

## Assumptions Made

These assumptions were made during extraction. If incorrect, requirements may need revision.

| ID | Assumption | Risk if Wrong | Related Gaps |
|----|------------|---------------|--------------|
| A-001 | Budget goals are monthly | Comparison calculations would be wrong | GAP-004 |
| A-002 | "Fresh check" means previous data can be deleted | User might want to keep data | - |
| A-003 | OpenAI API is acceptable for categorization | Need alternative if privacy concern | GAP-003 |
| A-004 | Standard bank CSV format with Date/Description/Amount | Parser might fail | GAP-002 |
| A-005 | User has basic technical ability to deploy web app | May need hosted solution | - |

---

## Decisions Made (From Conversation)

| Decision | Rationale | Source |
|----------|-----------|--------|
| Use AI for categorization | User explicitly requested "do it the ai way" | Line 52 |
| No manual corrections | "Close enough is fine" | Line 56 |
| Simple list output | Charts/graphs not needed | Line 64 |
| Web browser only | Not mobile app or desktop | Line 68 |
| Monthly usage pattern | Not weekly or daily | Line 84 |
| No historical tracking | "Fresh check each month" | Line 88 |
| Separate logins, shared budget | Both users access same household data | Lines 92-100 |
| Standard categories | User deferred to Claude's suggestion | Lines 104-106 |

---

## Priority Resolution Order

| Priority | Gap | Resolution Approach |
|----------|-----|---------------------|
| 1 | GAP-003 (API Key) | Ask user or provide instructions |
| 2 | GAP-002 (CSV Format) | Get sample file or use flexible parser |
| 3 | GAP-001 (Household Join) | Use suggested default (invite code) |
| 4 | GAP-005 (Date Range) | Use suggested default (current month) |
| 5 | GAP-004 (Time Period) | Use suggested default (monthly) |
| 6 | GAP-006 (Negatives) | Use suggested default (include credits) |

---

## Questions for Stakeholder

**Critical (blocks development):**
1. Do you have an OpenAI API key for AI categorization?

**High Priority (should resolve before development):**
2. Which bank do you use? Can you share a sample CSV (with amounts/descriptions redacted)?
3. Is invite code okay for your wife to join your household?

**Can proceed with defaults:**
4. Should we only count current month's transactions?
5. Should refunds reduce your spending totals?
