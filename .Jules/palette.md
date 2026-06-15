## 2024-06-15 - Missing Form Attributes in HTML Templates
**Learning:** The base HTML templates in this project consistently lack `name`, `aria-label`, and `required` attributes on form inputs, relying purely on visual `placeholder` attributes. This breaks screen reader accessibility, client-side validation, and functional form submissions (like `formsubmit.co` which requires the `name` attribute).
**Action:** When working on or modifying forms in this repository, explicitly check for and add `name`, `aria-label`, and `required` attributes to all form fields as standard practice.
