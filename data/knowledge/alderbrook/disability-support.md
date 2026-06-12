---
id: disability-support
name: Disability Support Allowance
country: Alderbrook (demo)
region: ""
level: demo
corpus: alderbrook
locale: en
currency: EUR
category: disability
source_url: ""
source_date: "fictional demo"
summary: Monthly allowance for people with a recognized disability and modest income.
benefit: "€380 per month, compatible with part-time employment"
apply_url: https://alderbrook.example/disability-support
documents:
  - ID document
  - Official disability recognition certificate stating the degree (%)
  - Recent payslips or bank statement (last 3 months)
deadline_note: "Applications accepted year-round; medical reassessment every 24 months."
eligibility:
  all_of:
    - fact: disability_status
      op: is_true
      value: true
      cite: "§2.1"
      label: "You have an officially recognized disability"
    - fact: disability_degree_pct
      op: gte
      value: 33
      cite: "§2.2"
      label: "Recognized disability degree is 33% or higher"
    - fact: monthly_income_eur
      op: lte
      value: 2000
      cite: "§2.3"
      label: "Monthly household income is €2,000 or less"
---

# Disability Support Allowance

> Sample document for the fictional jurisdiction of Alderbrook. Created for
> demonstration purposes — not real legal or benefits information.

## 1. Purpose

### §1.1 What this program is for
The Disability Support Allowance provides a stable monthly income
supplement to people whose recognized disability creates additional living
costs or limits their working capacity.

## 2. Eligibility

### §2.1 Recognized disability
The applicant must hold an official disability recognition issued by the
Alderbrook Assessment Board or an equivalent authority.

### §2.2 Minimum degree
The officially recognized disability degree must be 33% or higher, as
stated on the recognition certificate.

### §2.3 Income ceiling
Total net household income must not exceed €2,000 per month. Income from
part-time work is counted at 50% to encourage labour participation.

## 3. Amount

### §3.1 Allowance amount
The allowance is €380 per month. It is compatible with part-time
employment and with the Housing Support Allowance.

## 4. How to apply

### §4.1 Application procedure
Apply online at the Alderbrook Social Services Portal or in person at a
Citizen Service Office. If you do not yet have a disability recognition,
request the assessment first; the allowance cannot be granted without it.

## 5. Deadlines

### §5.1 Application window
Applications are accepted year-round. A medical reassessment is scheduled
every 24 months to confirm continued entitlement.
