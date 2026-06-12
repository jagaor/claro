---
id: carer-allowance
name: Carer's Allowance
country: Alderbrook (demo)
region: ""
level: demo
corpus: alderbrook
locale: en
currency: EUR
category: carer
source_url: ""
source_date: "fictional demo"
summary: Monthly allowance for people who care for a dependent relative at home.
benefit: "€210 per month plus pension credits for the caring period"
apply_url: https://alderbrook.example/carer-allowance
documents:
  - ID document
  - Dependent person's care-need certificate
  - Statement describing the care arrangement
  - Recent payslips or bank statement (last 3 months)
deadline_note: "Applications accepted year-round; the care situation is reviewed every 12 months."
eligibility:
  all_of:
    - fact: is_carer
      op: is_true
      value: true
      cite: "§2.1"
      label: "You regularly care for a dependent person at home"
    - fact: age
      op: gte
      value: 18
      cite: "§2.2"
      label: "You are 18 or older"
    - fact: monthly_income_eur
      op: lte
      value: 1900
      cite: "§2.3"
      label: "Monthly household income is €1,900 or less"
---

# Carer's Allowance

> Sample document for the fictional jurisdiction of Alderbrook. Created for
> demonstration purposes — not real legal or benefits information.

## 1. Purpose

### §1.1 What this program is for
The Carer's Allowance recognizes the work of people who provide regular,
unpaid care to a dependent relative at home, reducing the need for
residential care.

## 2. Eligibility

### §2.1 Care requirement
The applicant must provide regular care, at least 20 hours per week, to a
person with an officially assessed care need living in the same home or
nearby.

### §2.2 Minimum age
The applicant must be at least 18 years old.

### §2.3 Income ceiling
Total net household income must not exceed €1,900 per month.

## 3. Amount

### §3.1 Allowance amount
The allowance is €210 per month. Pension contributions are credited for
the full caring period.

## 4. How to apply

### §4.1 Application procedure
Apply at the Alderbrook Social Services Portal. The dependent person's
care-need certificate must be attached; if it is missing, request the care
assessment first.

## 5. Deadlines

### §5.1 Annual review
Applications are accepted year-round. The care situation is reviewed every
12 months.
