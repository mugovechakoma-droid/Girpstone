
## 2024-05-18 - Missing Form ARIA attributes and Icon Accessibility
**Learning:** Forms frequently rely on 'placeholder' attributes without proper 'aria-label' or 'name' attributes, which impairs screen reader usability and prevents form submission. Floating icons also lack 'aria-label' and use decorative icons without 'aria-hidden'.
**Action:** Always verify form inputs have explicit 'aria-label', 'name', and 'required' attributes. Ensure standalone icons have 'aria-label' on the link and 'aria-hidden="true"' on the decorative element.
