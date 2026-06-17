## 2024-11-20 - Form Accessibility Missing Labels
**Learning:** Found that base HTML template forms in this repository frequently lack `aria-label`, `name`, and `required` attributes, relying purely on non-accessible `placeholder` attributes. Missing `name` attributes also break submission for external services like formsubmit.co.
**Action:** When updating forms, ensure all three attributes (`aria-label`, `name`, `required`) are explicitly added to make the forms both accessible to screen readers and functional for basic validation and submission.
