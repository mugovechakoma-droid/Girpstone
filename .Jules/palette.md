## 2024-06-24 - Form Accessibility and Functionality in Templates
**Learning:** Found recurring issue where base HTML templates contain forms relying solely on placeholder attributes, omitting required, aria-label, and name attributes. This breaks accessibility for screen readers and functionality for form submissions like formsubmit.co.
**Action:** When updating forms, explicitly add `name`, `aria-label`, and `required` attributes to inputs and textareas to ensure both functional submissions and accessibility.
