## 2024-05-18 - Missing Form Attributes in Base Templates
**Learning:** Base HTML templates in this project often omit critical semantic attributes like `name`, `aria-label`, and `required`, relying purely on `placeholder` attributes which are not read consistently by screen readers and do not suffice for form data submission.
**Action:** When updating forms, always verify and explicitly add `name`, `aria-label`, and `required` attributes to inputs, textareas, and selects.
