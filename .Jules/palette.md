## $(date +%Y-%m-%d) - WhatsApp Floating Button Accessibility
**Learning:** Decorative FontAwesome icons inside anchor links act as poor substitutes for actual text when using screen readers.
**Action:** When using an icon-only link like a floating action button, apply an explicit `aria-label` to the `<a>` tag and `aria-hidden="true"` to the inner `<i>` element. Also ensure external links (`target="_blank"`) use `rel="noopener noreferrer"`.
