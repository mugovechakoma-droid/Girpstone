## 2024-06-28 - Missing ARIA Labels on Icon-Only Buttons
**Learning:** Icon-only buttons (like the floating WhatsApp button) often lack `aria-label` attributes, making them inaccessible to screen readers. Furthermore, decorative icons inside them (like FontAwesome `<i>` tags) can cause redundant or confusing announcements if not hidden.
**Action:** Always add explicit `aria-label` attributes to standalone icons acting as links/buttons. Also, explicitly add `aria-hidden="true"` to the inner decorative `<i>` elements to prevent redundant announcements.
