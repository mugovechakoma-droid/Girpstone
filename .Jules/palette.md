## 2024-05-24 - Accessibility and Functional Fixes for Base HTML Templates
**Learning:** Base HTML templates often lack `name`, `aria-label`, and `required` attributes, relying purely on placeholders. This not only creates accessibility barriers but also breaks third-party form submissions like formsubmit.co which depend on the `name` attribute.
**Action:** Always verify that all input and textarea elements have `name`, `aria-label`, and `required` attributes defined, especially when introducing external form submission integrations. Ensure email fields use `type="email"`.

## 2024-05-24 - Decorating Icons inside Standalone Action Elements
**Learning:** Decorative FontAwesome icons inside anchor links or buttons acting as standalone interactive elements (like the WhatsApp float) can cause redundant screen reader announcements if the parent already has an `aria-label`.
**Action:** When adding `aria-label` attributes to links or buttons containing decorative icons, explicitly add `aria-hidden="true"` to the `<i>` element.
