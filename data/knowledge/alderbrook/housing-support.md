---
id: housing-support
name: Housing Support Allowance
country: Alderbrook (demo)
region: ""
level: demo
corpus: alderbrook
locale: en
currency: EUR
category: housing
source_url: ""
source_date: "fictional demo"
summary: Monthly allowance that helps low-income tenants pay their rent.
benefit: "Up to €250 per month toward rent, paid directly to the tenant"
apply_url: https://alderbrook.example/housing-support
documents:
  - ID document
  - Rental contract in your name
  - Recent payslips or bank statement (last 3 months)
  - Municipal registration certificate
deadline_note: "Applications accepted year-round; allowance must be renewed every 12 months."
eligibility:
  all_of:
    - fact: housing_status
      op: eq
      value: renting
      cite: "§2.1"
      label: "You rent the home you live in"
    - fact: monthly_income_eur
      op: lte
      value: 1600
      cite: "§2.2"
      label: "Monthly household income is €1,600 or less"
    - fact: age
      op: gte
      value: 18
      cite: "§2.3"
      label: "You are 18 or older"
    - fact: residency_years
      op: gte
      value: 1
      cite: "§2.4"
      label: "You have lived in Alderbrook for at least 1 year"
---

# Housing Support Allowance

> Sample document for the fictional jurisdiction of Alderbrook. Created for
> demonstration purposes — not real legal or benefits information.

## 1. Purpose

### §1.1 What this program is for
The Housing Support Allowance helps households with modest incomes keep
stable housing by covering part of their monthly rent.

## 2. Eligibility

### §2.1 Tenancy requirement
The applicant must rent the dwelling in which they habitually live, under a
rental contract in their own name or in the name of a household member.

### §2.2 Income ceiling
Total net household income must not exceed €1,600 per month, averaged over
the three months before the application.

### §2.3 Minimum age
The applicant must be at least 18 years old on the date of application.

### §2.4 Residence requirement
The applicant must have been registered as a resident of Alderbrook for at
least one continuous year immediately before applying.

## 3. Amount

### §3.1 Allowance amount
The allowance covers 40% of monthly rent up to a maximum of €250 per month,
paid monthly to the tenant's bank account.

## 4. How to apply

### §4.1 Application procedure
Submit the application form online at the Alderbrook Housing Portal or in
person at any Citizen Service Office. Attach all documents listed in the
checklist; incomplete applications are returned within 10 working days.

## 5. Deadlines

### §5.1 Application window
Applications are accepted year-round. The allowance is granted for 12
months and must be renewed before the end of each period.
