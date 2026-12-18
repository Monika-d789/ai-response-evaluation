# Annotation Quality Review

## Review checklist
- [ ] Every record has an intent label.
- [ ] Every record has a sentiment label.
- [ ] All labels are valid values from the guidelines.
- [ ] The text supports the assigned labels.
- [ ] Review notes explain non-obvious decisions.
- [ ] Ambiguous examples are flagged rather than guessed.

## Practice observations
- T001 and T006 both concern order status, but their sentiment differs. T001 expresses dissatisfaction; T006 is a neutral question.
- T002 is a refund-related question but does not express negative emotion, so its sentiment is neutral.
- T003 and T007 are positive feedback statements, so FEEDBACK is more precise than GENERAL_ENQUIRY. They do not ask for order progress.

## Limitation and next step
These are illustrative labels created for practice, not a gold-standard dataset. A real annotation project should use agreed guidelines, independent review, and an adjudication process for disagreements.
