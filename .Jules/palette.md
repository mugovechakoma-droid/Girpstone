## 2024-05-24 - Form Field Accessibility and Submission Constraints
**Learning:** Base HTML templates often lack `aria-label`, `name`, and `required` attributes, relying purely on non-accessible `placeholder` attributes. This causes issues for screen readers and breaks form submission logic (like `formsubmit.co`) which requires `name` attributes to map fields.
**Action:** Always explicitly add `aria-label`, `name`, and `required` attributes when modifying or adding forms to ensure full accessibility and functional submissions.
