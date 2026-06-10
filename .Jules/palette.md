## 2026-06-10 - [Accessible Forms and Icons]
**Learning:** Found multiple places with missing ARIA labels on decorative FontAwesome icons in links and icon-only buttons, as well as forms lacking essential attributes like 'name', 'required', and using 'type="text"' instead of 'type="email"'.
**Action:** When adding aria-labels to links with decorative icons, explicitly set aria-hidden="true" on the <i> element. Also update form inputs for email to use 'type="email"' for mobile keyboards, and ensure name and required attributes are present on forms that submit via formsubmit.co or similar.
