## 2024-06-11 - Enforce Accessible Form Attributes
**Learning:** The codebase templates frequently rely purely on `placeholder` attributes for form fields. This pattern breaks screen reader accessibility (no labels) and silently breaks third-party form processors like formsubmit.co which require `name` attributes for data binding.
**Action:** Always enforce `aria-label`, `name`, and `required` attributes on all form inputs and textareas to ensure both functional data submission and proper screen reader announcements.
