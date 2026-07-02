## 2026-07-02 - Floating Action Button Accessibility
**Learning:** Standalone icons acting as links or buttons (e.g., floating action buttons) are completely inaccessible to screen readers without explicit ARIA labels. Furthermore, the inner icon element (like a FontAwesome `<i>`) can cause redundant or confusing announcements if not explicitly hidden.
**Action:** When adding or auditing icon-only links/buttons, always ensure the parent interactive element has a descriptive `aria-label` attribute, and the inner decorative icon element has `aria-hidden="true"`.
