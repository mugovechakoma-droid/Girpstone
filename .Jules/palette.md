## 2024-03-23 - Form Accessibility Improvement
**Learning:** Found multiple forms in `contact.html` and `index.html` lacking `aria-label`, `required`, and `name` attributes, relying purely on placeholders. This is an accessibility and functionality issue (for form submission platforms like formsubmit.co).
**Action:** When adding or modifying forms, ensure that inputs and textareas have explicit `name`, `required` (if applicable), and `aria-label` attributes to ensure screen reader support and form functionality.
