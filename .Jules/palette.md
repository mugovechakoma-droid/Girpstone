## 2024-05-24 - Form Accessibility and Functional Submissions
**Learning:** HTML forms designed purely with visual placeholders often omit `name`, `aria-label`, and `required` attributes. This breaks both screen reader compatibility (no labels) and third-party form submissions like formsubmit.co (no field names).
**Action:** Whenever updating form inputs without visible labels, explicitly add `name`, `aria-label`, and `required` attributes to ensure functional and accessible submissions.
