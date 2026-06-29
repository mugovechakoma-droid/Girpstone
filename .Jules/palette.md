## 2024-06-29 - Missing form attributes
**Learning:** The base HTML forms in this project frequently lack semantic `name`, `aria-label`, and `required` attributes, relying purely on non-accessible `placeholder` attributes. This breaks both screen reader compatibility and third-party form submissions like FormSubmit.co, which require a `name` attribute to function properly.
**Action:** Always verify that input elements include `name`, `aria-label`, and `required` attributes when modifying forms in this codebase.
