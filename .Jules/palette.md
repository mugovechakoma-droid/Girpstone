## 2024-05-19 - Form Accessibility Attributes
**Learning:** Found multiple instances where HTML forms lacked `name`, `aria-label`, and `required` attributes. This breaks functionality for services like `formsubmit.co` and makes forms inaccessible for screen readers, as they rely purely on visual `placeholder` text.
**Action:** Always add `aria-label` or explicit `<label>` tags for form inputs, along with `name` and `required` attributes to ensure functional completeness and accessibility.
