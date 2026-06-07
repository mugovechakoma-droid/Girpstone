## 2024-05-24 - Form Input Accessibility
**Learning:** Found a recurring pattern in the HTML where form inputs rely purely on the `placeholder` attribute for both visual labeling and functional identity, completely missing `name`, `aria-label`, and `required` attributes. This breaks screen reader accessibility, validation, and third-party form processors (like formsubmit.co).
**Action:** When adding or updating forms, always explicitly ensure `aria-label` (if visual `<label>` is omitted), `name`, and `required` attributes are present.
