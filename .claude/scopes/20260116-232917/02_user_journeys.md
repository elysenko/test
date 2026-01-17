# User Journeys

**Session:** 20260116-232917
**Extracted:** 2026-01-16T23:41:42Z

---

## J-001: First-Time Setup

| Field | Value |
|-------|-------|
| **Name** | Household Member - Initial Budget Setup |
| **Actor/Persona** | New user (household member) |
| **Trigger** | User wants to start tracking their household budget |
| **Pre-conditions** | - User has access to the web app URL<br>- User has email address for registration |

### Steps

1. User navigates to web app
2. User registers for a new account (email/password)
3. User logs in
4. User creates/joins a household (first user creates, second user joins)
5. User sets up budget goals by category:
   - Enters category name (or selects from defaults)
   - Enters monthly budget amount
   - Repeats for each category
6. User sees empty budget comparison (no transactions yet)

| Field | Value |
|-------|-------|
| **Post-conditions** | - User account created<br>- Household exists with budget goals<br>- User ready to upload transactions |
| **Exception Paths** | - Registration fails (email already exists)<br>- User forgets to set any budget goals |
| **Data Touched** | User, Household, BudgetGoal |
| **Related Features** | F-001, F-002, F-003 |
| **Evidence** | "set up my budget goals" (line 72), "Log in → Set budget goals (first time)" (line 123) |

---

## J-002: Monthly Budget Check

| Field | Value |
|-------|-------|
| **Name** | Household Member - Monthly Transaction Upload and Review |
| **Actor/Persona** | Existing user (household member) |
| **Trigger** | End of month / user wants to check spending against budget |
| **Pre-conditions** | - User has account and is logged in<br>- Household has budget goals set<br>- User has CSV export from bank |

### Steps

1. User logs in to web app
2. User navigates to upload section
3. User selects CSV file from their computer
4. User uploads the CSV file
5. System parses transactions from CSV
6. AI automatically categorizes each transaction
7. System calculates totals per category
8. User sees comparison list:
   - Each category shows: "Category: $X spent / $Y budget"
   - Over-budget categories are highlighted
9. User reviews their spending vs goals

| Field | Value |
|-------|-------|
| **Post-conditions** | - Transactions processed<br>- User can see spending vs budget comparison |
| **Exception Paths** | - CSV format not recognized<br>- CSV parsing fails<br>- Some transactions cannot be categorized |
| **Data Touched** | Transaction, Category, BudgetGoal |
| **Related Features** | F-004, F-005, F-006 |
| **Evidence** | "upload my transactions" (line 76), "You upload the CSV, the AI categorizes everything, and then what do you see? Just the comparison list" - "just the comparison list" (lines 78-80), "monthly" usage (line 84) |

---

## J-003: Second Household Member Onboarding

| Field | Value |
|-------|-------|
| **Name** | Spouse - Join Existing Household |
| **Actor/Persona** | Second household member (spouse) |
| **Trigger** | First household member has set up budget, spouse wants to access |
| **Pre-conditions** | - Household already exists with budget goals<br>- First user has shared household invitation/code |

### Steps

1. Spouse navigates to web app
2. Spouse registers for new account
3. Spouse joins existing household (via invite link/code)
4. Spouse sees existing budget goals
5. Spouse can now upload transactions
6. Spouse sees same spending comparison as other household member

| Field | Value |
|-------|-------|
| **Post-conditions** | - Second user linked to household<br>- Both users see same data |
| **Exception Paths** | - Invalid invite code<br>- Household not found |
| **Data Touched** | User, Household |
| **Related Features** | F-001, F-002 |
| **Evidence** | "separate logins" (line 92), "same household budget" (line 96), "Either of you can upload transactions, and you both see the same spending vs goals comparison" (line 98) |

---

## Journey Summary

| ID | User Type | Goal | Key Steps |
|----|-----------|------|-----------|
| J-001 | New User | Set up household budget | Register → Create Household → Set Budget Goals |
| J-002 | Existing User | Check monthly spending | Login → Upload CSV → View Comparison |
| J-003 | Spouse | Join household | Register → Join Household → Access Shared Budget |

---

## User Flow Diagram

```
                    ┌─────────────────┐
                    │   New User      │
                    └────────┬────────┘
                             │
                    ┌────────▼────────┐
                    │    Register     │
                    └────────┬────────┘
                             │
              ┌──────────────┴──────────────┐
              │                             │
     ┌────────▼────────┐          ┌────────▼────────┐
     │ Create Household │          │ Join Household  │
     │   (First User)   │          │  (Spouse)       │
     └────────┬────────┘          └────────┬────────┘
              │                             │
     ┌────────▼────────┐                    │
     │ Set Budget Goals │                    │
     └────────┬────────┘                    │
              │                             │
              └──────────────┬──────────────┘
                             │
                    ┌────────▼────────┐
                    │   Upload CSV    │
                    └────────┬────────┘
                             │
                    ┌────────▼────────┐
                    │ AI Categorizes  │
                    └────────┬────────┘
                             │
                    ┌────────▼────────┐
                    │ View Comparison │
                    └─────────────────┘
```

---

## Frequency

| Journey | Frequency | Evidence |
|---------|-----------|----------|
| J-001 | Once per user | One-time setup |
| J-002 | Monthly | "monthly" (line 84) |
| J-003 | Once per spouse | One-time onboarding |
