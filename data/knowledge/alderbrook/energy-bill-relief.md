---
id: energy-bill-relief
name: Energy Bill Relief Credit
country: Alderbrook (demo)
region: ""
level: demo
corpus: alderbrook
locale: en
currency: EUR
category: energy
source_url: ""
source_date: "fictional demo"
summary: Quarterly credit on electricity and heating bills for vulnerable households.
benefit: "€120 credit per quarter applied directly to energy bills"
apply_url: https://alderbrook.example/energy-relief
documents:
  - ID document
  - Recent energy bill in your name or your household's
  - Proof of income or unemployment registration
deadline_note: "Apply before the 15th of the last month of each quarter to receive that quarter's credit."
eligibility:
  all_of:
    - any_of:
        - fact: monthly_income_eur
          op: lte
          value: 1400
          cite: "§2.1"
          label: "Monthly household income is €1,400 or less"
        - fact: employment_status
          op: eq
          value: unemployed
          cite: "§2.2"
          label: "You are registered as unemployed"
    - none_of:
        - fact: savings_eur
          op: gt
          value: 20000
          cite: "§2.3"
          label: "Household savings above €20,000"
---

# Energy Bill Relief Credit

> Sample document for the fictional jurisdiction of Alderbrook. Created for
> demonstration purposes — not real legal or benefits information.

## 1. Purpose

### §1.1 What this program is for
The Energy Bill Relief Credit protects vulnerable households from energy
poverty by crediting part of their electricity and heating costs each
quarter.

## 2. Eligibility

### §2.1 Income route
Households whose total net income does not exceed €1,400 per month qualify
through the income route.

### §2.2 Unemployment route
Households where the applicant is registered as unemployed qualify through
the unemployment route, regardless of previous salary.

### §2.3 Savings disqualifier
Households with savings above €20,000 are excluded from the credit, even
if they qualify through either route above.

## 3. Amount

### §3.1 Credit amount
The credit is €120 per quarter, applied directly by the energy supplier to
the household's bills.

## 4. How to apply

### §4.1 Application procedure
Apply online at the Alderbrook Energy Portal with a recent energy bill.
The credit appears on the next bill after approval; no cash is paid out.

## 5. Deadlines

### §5.1 Quarterly cut-off
Apply before the 15th of the last month of a quarter to receive that
quarter's credit. Later applications count toward the following quarter.
