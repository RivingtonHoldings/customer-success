# QA: Fix Validation Errors and Required Fields (Stellar, P2)

Draft: `workstreams/stellar-add-edit/drafts/2026-12-29-fix-validation-errors-and-required-fields.md`
Notion: https://app.notion.com/p/4228b9e0143881608ea9cfcada9087c5
Status: Draft, December 29, 2026. Not scored with the Fin-readiness scorecard. One confirm marker is open.

Sources: Tara's P2 screenshots (files 11, 13 to 15, 62, 121) and tests, and `docs/p2-screenshot-facts.md`. No Baldwin article was used.

## Open items

- [confirm] Real error messages and how to reach the field with the error. The only message seen is the empty required field one.
- No error appeared for four tests (Coming Soon with Office Exclusive, city and county mismatch, Tax ID format, past Expiration Date). Tara is raising them. The article does not mention missing checks, by Tara's standing feedback.
- The Errors count meaning is read from its label; no nonzero count has been seen.
- "Couldn't submit" was seen once, on staging, and was likely a system error. Retry did not work that time.
- Common blockers come from observed required fields, not from support data.
- Jump to next and "Please fill out this field." confirmed by file 122. Tara confirmed December 30, 2026 that Jump to next moves to the next empty field; whether it also visits error fields is unknown.
- Mobile not checked; the article relies on mobile Add/Edit parity.
- Roles property stays blank until role names are final.

## Fin test questions

1. What do the required and error counts mean?
2. How do I find the field that is blocking Submit?
3. Why is my Submit button grayed out?
4. What does "Couldn't submit" mean?
5. Which blockers come up most often?
