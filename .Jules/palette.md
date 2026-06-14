## 2024-05-24 - Missing Form Accessibility Attributes
**Learning:** Base HTML templates across the app (like in contact.html, index.html, blog.html) consistently lack `aria-label`, `name`, and `required` attributes, relying entirely on visual `placeholder` text which makes them inaccessible to screen readers and breaks external form submission endpoints like formsubmit.co.
**Action:** When working with forms in this project, explicitly add `aria-label`, `name`, and `required` attributes to inputs and textareas to ensure both accessibility and functionality.
