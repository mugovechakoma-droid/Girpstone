## 2024-05-24 - Accessibility on forms
**Learning:** Found that base HTML forms in this project frequently lack `aria-label` attributes and properly associated labels, relying solely on `placeholder` for accessibility.
**Action:** When working on forms, ensure labels or `aria-label`s are provided, especially on inputs. On icon-only links like the WhatsApp floating button, ensure it has an `aria-label` and the `<i>` element has `aria-hidden="true"`.
