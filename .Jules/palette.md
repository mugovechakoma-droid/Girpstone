## 2024-03-20 - Fix Missing Form Accessibility Attributes
**Learning:** Forms across this project rely purely on non-accessible `placeholder` attributes, lacking semantic `aria-label`, functional `name`, and validation `required` attributes. This breaks accessibility for screen readers and creates broken form submissions.
**Action:** When adding or updating forms in this repository, explicitly add `aria-label`, `name`, and `required` attributes to all form inputs.
