---
id: food-assistance
name: Food Assistance Card
country: Alderbrook (demo)
region: ""
level: demo
corpus: alderbrook
locale: en
currency: EUR
category: food
source_url: ""
source_date: "fictional demo"
summary: Monthly prepaid card for groceries for households in economic hardship.
benefit: "€150 per month on a prepaid card accepted in all major supermarkets"
apply_url: https://alderbrook.example/food-assistance
documents:
  - ID document
  - Proof of income or unemployment registration
  - Municipal registration certificate
deadline_note: "Applications accepted year-round; entitlement is reviewed every 6 months."
eligibility:
  any_of:
    - fact: monthly_income_eur
      op: lte
      value: 1100
      cite: "§2.1"
      label: "Monthly household income is €1,100 or less"
    - fact: employment_status
      op: eq
      value: unemployed
      cite: "§2.2"
      label: "You are registered as unemployed"
---

# Food Assistance Card

> Sample document for the fictional jurisdiction of Alderbrook. Created for
> demonstration purposes — not real legal or benefits information.

## 1. Purpose

### §1.1 What this program is for
The Food Assistance Card guarantees that households going through economic
hardship can cover basic food needs with dignity, using a normal payment
card instead of vouchers.

## 2. Eligibility

### §2.1 Income route
Households whose total net income does not exceed €1,100 per month qualify
through the income route.

### §2.2 Unemployment route
Households where the applicant is registered as unemployed qualify through
the unemployment route while the registration remains active.

## 3. Amount

### §3.1 Card amount
The card is loaded with €150 each month and is accepted in all major
supermarkets in Alderbrook.

## 4. How to apply

### §4.1 Application procedure
Apply at any Citizen Service Office or online at the Alderbrook Social
Services Portal. Cards are issued within 10 working days of approval.

## 5. Deadlines

### §5.1 Review period
Applications are accepted year-round; entitlement is reviewed every 6
months against current income and employment status.
