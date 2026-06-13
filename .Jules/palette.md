## 2024-06-13 - Form Markup Accessibility Issues
**Learning:** HTML forms across the project heavily rely on non-accessible `placeholder` attributes instead of proper labels, `aria-label`, `name`, and `required` attributes, which breaks screen-reader accessibility and hinders native HTML validation.
**Action:** When updating forms, always ensure explicit `aria-label` (if no visible label exists), `name` (for submission), and `required` attributes are added to inputs and textareas to guarantee baseline accessibility and functionality.
