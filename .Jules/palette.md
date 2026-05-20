## 2024-05-20 - Standalone Icon Accessibility
**Learning:** Standalone icon links (like the floating WhatsApp button) need explicit `aria-label` attributes on the anchor tag and `aria-hidden="true"` on the icon itself to prevent screen readers from reading raw icon font characters.
**Action:** Always add `aria-label` to the parent link/button and `aria-hidden="true"` to decorative `<i class="fa..."></i>` elements.
