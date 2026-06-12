---
id: child-family-benefit
name: Child & Family Benefit
country: Alderbrook (demo)
region: ""
level: demo
corpus: alderbrook
locale: en
currency: EUR
category: family
source_url: ""
source_date: "fictional demo"
summary: Monthly benefit per dependent child for low and middle income families.
benefit: "€70 per month for each dependent child under 18"
apply_url: https://alderbrook.example/child-benefit
documents:
  - ID document
  - Family book or birth certificates of the children
  - Recent payslips or bank statement (last 3 months)
  - Municipal registration certificate
deadline_note: "Apply within 6 months of a child's birth or of moving to Alderbrook for full back-payment."
eligibility:
  all_of:
    - fact: children_count
      op: gte
      value: 1
      cite: "§2.1"
      label: "At least one dependent child under 18 lives with you"
    - fact: monthly_income_eur
      op: lte
      value: 1800
      cite: "§2.2"
      label: "Monthly household income is €1,800 or less"
---

# Child & Family Benefit

> Sample document for the fictional jurisdiction of Alderbrook. Created for
> demonstration purposes — not real legal or benefits information.

## 1. Purpose

### §1.1 What this program is for
The Child & Family Benefit supports families with the everyday costs of
raising children — food, clothing, and school expenses.

## 2. Eligibility

### §2.1 Dependent children
At least one dependent child under 18 must live in the applicant's
household and be registered at the same address.

### §2.2 Income ceiling
Total net household income must not exceed €1,800 per month. The ceiling
applies regardless of the number of children.

## 3. Amount

### §3.1 Benefit amount
The benefit is €70 per month for each dependent child under 18, paid
monthly to the main caregiver's account.

## 4. How to apply

### §4.1 Application procedure
Apply online at the Alderbrook Family Portal or in person at a Citizen
Service Office. Both parents' incomes are assessed when they live at the
same address.

## 5. Deadlines

### §5.1 Back-payment window
Apply within 6 months of a child's birth — or of the family's move to
Alderbrook — to receive full back-payment from the qualifying date.
