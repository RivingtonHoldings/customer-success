# QA: Which Listing Status Should I Use? (Stellar, P2)

Draft: `workstreams/stellar-add-edit/drafts/2026-12-01-which-listing-status-should-i-use.md`
Notion: https://app.notion.com/p/4228b9e0143881faa0d3c46f34538c47
Status: Draft, December 1, 2026. Not scored with the Fin-readiness scorecard. Five confirm markers are open.

Sources: Stellar's Discovery Outcomes Document, Status Rules tab (the status change matrix Tara's team pointed to on December 1, 2026), the team's answers to three questions that day (relayed by Tara), and the P2 staging screenshots in `docs/p2-screenshot-facts.md`. No Baldwin article was used.

## Open items

- [confirm] Stellar's definition of each status in member terms. The definitions of Pending, Temporarily Off-Market, Withdrawn, Canceled, and Active are written from ordinary real estate use; only the Coming Soon, Expired, Incomplete, and closing-status lines come from the matrix and product's answers. Replace with Stellar's wording.
- [confirm] Whether the label is Withdrawn or Withdrawn Conditional. The matrix says Withdrawn Conditional; the Listing Status dropdown on an Active draft showed Withdrawn. The article uses Withdrawn.
- [confirm] Which status changes an Agent Limited account can make and which need broker approval. The matrix has a separate Agent Limited block. My reading of it, from a low-resolution view: Withdrawn is not available, and a red "broker approval required" edge marks changes to Active (other than from Coming Soon), Temporarily Off-Market, and Expired, but not Pending, Canceled, Sold, or Leased. Verify with the sheet before writing it.
- [confirm] What happens on the Conditions Expiration Date. The matrix marks Withdrawn to Canceled as "automated plus manual permitted" on that date, within 30 days.
- [confirm] What a member does after a time limit passes, and how long an Expired listing is locked. This is the sheet's own open question 3 (the timeframe that Expired listings lock out entirely, and whether it depends on the account's access level).
- Sheet open question 1: whether users may delete a Sold Data Entry Only (SDEO) listing they entered. Belongs to article 10.
- Sheet open question 4: whether broker accounts differ from the table. The article does not mention brokers.
- Product answers (December 1, 2026, relayed by Tara): the Matrix rules for Coming Soon (14 days), Canceled (back to Active within 30 days), and Withdrawn Conditional (Conditions Expiration Date) apply in P2. Sold and Leased are the closing statuses, per the MLS Status options.
- The matrix is a design document. Nobody has run a status change end to end in P2 staging (Submit does not work for Tara), so the table states the rules, not what the screen does. Recheck after Submit works.
- The matrix's Coming Soon row says "Allowed for 14 days", and the Coming Soon to Active move happens on the Coming Soon End Date. The DOD's 12:00 AM ET on day 15 is not in the article until confirmed.
- Sold will require further fields; not built (product). The article does not mention them. Recheck with articles 8 and 10.
- Incomplete relates to Draft in a way that is still open (article 1). The article says only what product said: a listing saved without a formal status to finish later.
- Links to articles 5, 7, 8, 11, 12, and 6 point at proposed stubs whose titles may change; articles 9 and 10 are not linked. Update the links when those drafts exist.
- Roles property is blank until someone confirms whether Agent Limited and other roles differ.
- Notion Article Name is now title case.

## Fin test questions

1. What does Temporarily Off-Market mean?
2. Which status should I use when I have an accepted offer?
3. Can I change a Sold listing back to Active?
4. How long does a listing stay Coming Soon?
5. Can I change a listing to Coming Soon after I create it?
6. How long can I move a Canceled listing back to Active?
