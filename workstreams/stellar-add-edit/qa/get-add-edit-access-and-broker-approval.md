# QA: Get Add/Edit Access and Broker Approval (Stellar, P2)

Draft: `workstreams/stellar-add-edit/drafts/2026-12-14-get-add-edit-access-and-broker-approval.md`
Notion: https://app.notion.com/p/4228b9e01438811aa75ad1fbd9a2f339
Status: Draft, December 14, 2026. Not scored with the Fin-readiness scorecard. Eight confirm markers are open; the approval workflow is not built in P2 yet, so most of the article waits on product.

Sources: the Roster Data Contract and MUC Levels tabs of the Discovery Outcomes Document (Matrix-era, "Needs API Verification"), and the product team's answers relayed by Tara on December 14, 2026. No screenshots yet; Visuals Included is No. No Baldwin article was used.

## What the sources say

- Access comes from Stellar's CRM: the Access Level picklist is the sole field that determines a member's MUC level (the mapping is not 1:1), Member Type is separate, and AccessFlag values 0, 5, or 7 mean a user is provisioned and can log in. Subscription Status (several Active values) is simplified to Active or Inactive by the CRM API. All marked "Needs API Verification".
- Product (Alex Sabel): there is no roster management in the app today. The MLS is the likely contact for access changes ("I would imagine"). The approval workflow is not built, targeted for the week of December 14; the broker gets some view of listings pending approval; a prototype exists and may look different when released. Agents should not see listings in Manage Listings they cannot edit. Once a listing closes or expires, the form probably prevents submitting updates, and the UX is not settled. Role names are not final.
- Matrix-era access levels (MUC Levels tab): Agent Limited listings go to a broker approval queue and do not go live on their own; brokers can require approval; an office assistant can enter and modify all listings owned by their office. Role names are not used in the article because it is unconfirmed whether members see them.

## Added December 14, 2026 (Roster Data tab, Matrix-era, Needs API Verification)

- Listing Approval Required is a separate broker-controlled setting in the Broker Portal that requires approval before publication; the sheet says not to infer it from Agent Limited or another access level. The article now says this and no longer ties approval to access levels. Used when a broker wants approval for all new listings by agents in their office.
- On Roster is a Y/N setting controlling whether a member can be selected as a listing or selling agent; assistants are typically off the roster; it does not affect Add/Edit access. Added to the assistants section.
- CRM office changes propagate to Matrix, but existing listings do not transfer automatically; an agent moving offices may lose edit access to listings the old office keeps. Added to Why Edit is unavailable, with a marker for P2.

## Open items

- [confirm] Who a member contacts to change an access level, and how long it takes to reach Perchwell.
- [confirm] What a member sees on submit when approval is required; whether a pending listing shows on the Listings page and under which MLS Status; whether it stays editable.
- [confirm] Where the broker approves; whether approval makes the listing live at once; notification; rejection; whether later status or price changes need approval again.
- [confirm] Whether the approval workflow is available yet.
- [confirm] What an assistant can do in Perchwell, including for a team lead (article 14).
- [confirm] What a member sees when a listing cannot be edited.
- [confirm] That P2 removes edit access after a member moves offices.
- [confirm] Which statuses stop the form from accepting a submit. Conflicts with Tara's December 14 observations: Expired and Canceled listings changed back to Active, and the Selling Agent was editable on a Sold listing. Settle this before articles 8, 9, and 12 go to review.
- Roles property stays blank until role names are final.
- Follow-up questions for product were drafted December 14; add the answers here.

## Fin test questions

1. How do I get Add/Edit access?
2. Why can't I publish my listing?
3. Why does my listing say it needs broker approval?
4. Where does my broker approve my listing?
5. Why can't I edit this listing?
6. Can my assistant enter listings for me?
7. Who changes my access level?
