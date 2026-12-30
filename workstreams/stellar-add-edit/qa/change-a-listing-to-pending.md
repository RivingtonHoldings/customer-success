# QA: Change a Listing to Pending (Stellar, P2)

Draft: `workstreams/stellar-add-edit/drafts/2026-12-01-change-a-listing-to-pending.md`
Notion: https://app.notion.com/p/4228b9e014388174a6c6f194dbfb2fdd
Status: Draft, December 10, 2026. Not scored with the Fin-readiness scorecard. Three confirm markers are open (backup offer workflow, feed and location of Backups Requested, and the Expected Closing Date), so it is not ready for review.

Sources: Tara's P2 staging screenshots of an Active listing switched to Pending (files 58, 59, 60), the Status Rules tab of the Discovery Outcomes Document, Tara's answers on December 10, 2026, and `docs/p2-screenshot-facts.md`. No Baldwin article was used.

## Open items

- Resolved December 10, 2026 (Tara): the MLS Status column on the Listings page shows a listing's current status, so a submitted Pending listing shows Pending. The article states this from her answer; she did not test a Pending Submit.
- Resolved: the Progress count of 6 is Pending's five fields plus Association/Manager Contact Name (file 61), an inference. Submit is blocked until required fields are filled and errors fixed; the Submit button shows "Fill in required fields and fix errors to submit" on hover (file 62).
- Resolved: Pending with contingency is not a separate status; a contingency is marked in the Contract Status (Contingencies) field (Tara).
- Resolved December 10, 2026 (Tara): the option reads "Pending 3rd Party Approval" (the dropdown cuts it off as "Pending 3rd Party Appro"), and the ten options in files 64 and 65 are the full list; the scroll bar sits at the bottom after Right of 1st Refusal.
- Answered December 10, 2026 by the Perchwell team (Andy Trujillo, via Tara): there is no specific workflow for accepting a backup offer; he would expect the member to change the listing back to Active and then to Pending again to enter the new contract details. The article states this and carries a narrow [confirm] because it is his expectation, not a confirmed workflow. Tara has not replied to his question about what else she expected.
- Answered: Backups Requested and Expected Closing Date are local Perchwell fields with no RESO mapping; the team does not think they go out in public feeds and expects them to be searchable and filterable. "AFAIK" and "I do not think", so the article hedges and carries [confirm] markers.
- [confirm] Where Backups Requested and Expected Closing Date show on the listing in Perchwell. Tara sees nothing on the listing page.
- Resolved by removal: the selling agent ID error. The team does not know the error. In P2 the Selling Agent field is a member record picker listing all MLS members, and it is required when a listing moves to a closed status. The Selling Agent errors section was removed from the article; the Fin test question about it stays unanswerable. If Tara can find the error in P1, add it back.
- Roles property is blank until someone confirms whether Agent Limited and other roles differ.
- Status Rules: Pending is allowed from Withdrawn Conditional and Expired only within 30 days. The article does not state this because the Pending article starts from the Pending dropdown; article 4 carries the transition table.
- The header read "The request was sent, but its result could not be loaded." on one screenshot. Not mentioned in the article; likely a staging hiccup.
- Notion Article Name is title case.

## Fin test questions

1. How do I change a listing to Pending?
2. What fields are required to make a listing Pending?
3. What is the difference between Pending and Pending with contingency?
4. How do I mark that I want backup offers?
5. What is the expected closing date for?
6. Can I change a Coming Soon listing straight to Pending?

December 30, 2026: added the canceled pending sale section from Stellar Rule 06.09 (https://rules.stellarmls.com/article/article-0609-reporting-cancellation-of-pending-and-contingent-pending-sales): reinstate to Active within two days, excluding weekends and federally recognized holidays.
