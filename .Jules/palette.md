## 2024-05-24 - Accessible Forms
**Learning:** Found multiple instances where form inputs relied solely on placeholder text for visual context, missing vital `name`, `aria-label`, and `required` attributes. This both hurts screen reader users (no context) and breaks form submission functions (missing name).
**Action:** When working on form inputs, always ensure functional and accessible attributes (`name`, `aria-label`, `required`) are included, even if placeholder text is present.
