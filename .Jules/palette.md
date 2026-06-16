## 2024-06-16 - Form Accessibility Improvements

**Learning:** When developing forms, especially in base templates, relying solely on `placeholder` attributes is a recurring accessibility and usability issue. Placeholders are not consistently read by screen readers as accessible names. Furthermore, missing `name` attributes break functionality for many backend processors (like `formsubmit.co`), and missing `required` attributes fail to provide built-in client-side validation.

**Action:** Always ensure that every form input, select, and textarea element explicitly includes `aria-label` (if an explicit `<label>` is not present), `name`, and `required` attributes. Do not rely on placeholders for accessible naming or instructions.
