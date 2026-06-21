## 2026-06-21 - Form Accessibility and Usability Enhancements
**Learning:** Base HTML templates often lack critical form attributes (`name`, `aria-label`, `required`), relying purely on non-accessible `placeholder` attributes. This breaks screen reader compatibility, native browser validation, and form submission data tracking.
**Action:** When updating forms, always ensure `name`, `aria-label` (if visible `<label>` is absent), and `required` attributes are explicitly added to input and textarea fields.
