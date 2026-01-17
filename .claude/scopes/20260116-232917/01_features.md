# Features Catalog

**Session:** 20260116-232917
**Extracted:** 2026-01-16T23:41:42Z

---

## F-001: User Authentication

| Field | Value |
|-------|-------|
| **Name** | User Authentication |
| **Description** | Users can create accounts and log in with separate credentials. Each user has their own login but shares access to a household budget. |
| **User Story** | As a household member, I want to log in with my own account so that I can access our shared budget securely. |
| **Acceptance Criteria** | - Users can register with email/password<br>- Users can log in and log out<br>- Sessions persist appropriately<br>- Multiple users can have separate accounts |
| **Priority** | Must Have |
| **Stakeholder Source** | User |
| **Evidence** | "separate logins" (line 92), "you and wife have separate accounts" confirmed "yes" (line 129) |
| **Related Features** | F-002 (Shared Household Budget) |
| **Confidence** | HIGH |

---

## F-002: Shared Household Budget

| Field | Value |
|-------|-------|
| **Name** | Shared Household Budget |
| **Description** | Multiple users (household members) share access to the same budget goals and transaction data. Both can upload transactions and view the same spending comparison. |
| **User Story** | As a household member, I want to share a budget with my spouse so that we can track our combined household spending together. |
| **Acceptance Criteria** | - Multiple users can be linked to same household<br>- All linked users see same budget goals<br>- All linked users see same transaction totals<br>- Either user can upload transactions |
| **Priority** | Must Have |
| **Stakeholder Source** | User |
| **Evidence** | "same household budget" (line 96), "you'd both log in separately, but see and contribute to the same shared budget. Either of you can upload transactions, and you both see the same spending vs goals comparison. Correct?" - "yes" (lines 98-100) |
| **Related Features** | F-001 (User Authentication), F-003 (Budget Goals) |
| **Confidence** | HIGH |

---

## F-003: Budget Goal Setup

| Field | Value |
|-------|-------|
| **Name** | Budget Goal Setup |
| **Description** | Users can manually enter budget goals by category (e.g., Groceries: $500/month). Goals are per-category spending limits. |
| **User Story** | As a budget-conscious user, I want to set spending goals for each category so that I have clear targets to stay within. |
| **Acceptance Criteria** | - User can create budget goals by category<br>- Goals have a category name and dollar amount<br>- Goals are monthly<br>- Goals can be edited<br>- Standard categories available: Groceries, Dining Out, Transportation, Shopping, Entertainment, Bills/Utilities, Other |
| **Priority** | Must Have |
| **Stakeholder Source** | User |
| **Evidence** | "enter them myself" (line 60), "set up budget goals like 'Groceries: $500/month'" (line 74), categories: "Groceries, Dining Out, Transportation, Shopping, Entertainment, Bills/Utilities, and Other" (line 106) |
| **Related Features** | F-006 (Spending Comparison) |
| **Confidence** | HIGH |

---

## F-004: CSV Transaction Upload

| Field | Value |
|-------|-------|
| **Name** | CSV Transaction Upload |
| **Description** | Users can upload a CSV file exported from their bank containing transaction data. The system parses the CSV and extracts transactions. |
| **User Story** | As a user, I want to upload my bank's CSV export so that I don't have to manually enter each transaction. |
| **Acceptance Criteria** | - User can upload a CSV file<br>- System parses standard bank CSV formats<br>- Transactions are extracted with date, description, amount<br>- Upload errors are handled gracefully |
| **Priority** | Must Have |
| **Stakeholder Source** | User |
| **Evidence** | "upload my transactions" (line 76), "csv" (line 44), "Upload CSV transactions from bank" confirmed (line 118) |
| **Related Features** | F-005 (AI Categorization) |
| **Confidence** | HIGH |

---

## F-005: AI Transaction Categorization

| Field | Value |
|-------|-------|
| **Name** | AI Transaction Categorization |
| **Description** | The system automatically categorizes uploaded transactions into budget categories using AI. Approximate categorization is acceptable - no manual correction needed. |
| **User Story** | As a user, I want transactions automatically categorized so that I don't have to manually assign each one. |
| **Acceptance Criteria** | - Transactions are automatically assigned categories<br>- AI uses transaction description to determine category<br>- Categories match budget goal categories<br>- "Close enough" accuracy is acceptable |
| **Priority** | Must Have |
| **Stakeholder Source** | User |
| **Evidence** | "I want you to categorize it and do it the ai way" (line 52), "close enough is fine" (line 56), "AI auto-categorizes transactions" confirmed (line 119) |
| **Related Features** | F-004 (CSV Upload), F-006 (Spending Comparison) |
| **Confidence** | HIGH |

---

## F-006: Spending vs Budget Comparison

| Field | Value |
|-------|-------|
| **Name** | Spending vs Budget Comparison |
| **Description** | Display a simple list showing actual spending compared to budget goals for each category. Format: "Category: $X spent / $Y budget". |
| **User Story** | As a user, I want to see my spending compared to my goals so that I know if I'm staying within budget. |
| **Acceptance Criteria** | - Shows each category with spent amount and budget goal<br>- Simple list format (not charts/graphs)<br>- Clear indication of over/under budget<br>- Updates when new transactions uploaded |
| **Priority** | Must Have |
| **Stakeholder Source** | User |
| **Evidence** | "simple list showing 'Groceries: $450 spent / $500 budget'" - "simple list is fine" (lines 62-64), "just the comparison list" (line 80), "Show spending vs budget comparison as simple list" confirmed (line 120) |
| **Related Features** | F-003 (Budget Goals), F-005 (AI Categorization) |
| **Confidence** | HIGH |

---

## Feature Summary

| ID | Feature | Priority | Complexity |
|----|---------|----------|------------|
| F-001 | User Authentication | Must Have | Medium |
| F-002 | Shared Household Budget | Must Have | Medium |
| F-003 | Budget Goal Setup | Must Have | Low |
| F-004 | CSV Transaction Upload | Must Have | Medium |
| F-005 | AI Transaction Categorization | Must Have | Medium |
| F-006 | Spending vs Budget Comparison | Must Have | Low |

**Total Features:** 6
**Must Have:** 6
**Should Have:** 0
**Could Have:** 0

---

## Explicitly Out of Scope

Based on conversation:
- Historical data / month-over-month tracking ("fresh check each month" - line 88)
- Manual category correction ("close enough is fine" - line 56)
- Charts and graphs ("simple list is fine" - line 64)
- Mobile app / desktop app (web browser only - line 68)
