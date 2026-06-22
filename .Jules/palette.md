## 2024-05-24 - Form Input Accessibility and Submission
**Learning:** Found a recurring pattern where form input fields (`<input>`, `<textarea>`) lack essential accessibility attributes (`aria-label`) and functional attributes (`name`, `required`), relying purely on visual `placeholder` text. This causes accessibility issues for screen readers and prevents proper form submission behavior (e.g. to formsubmit.co).
**Action:** Ensure all new and existing form elements explicitly include `aria-label`, `name`, and `required` attributes, in addition to `type` and `placeholder`.
