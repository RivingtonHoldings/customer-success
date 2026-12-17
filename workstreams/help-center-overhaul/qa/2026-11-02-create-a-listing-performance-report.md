# QA: Create a Listing Performance Report

New article, no old version. Sources: launch fact sheet `perchwell-marketing/workstreams/launches/2026-11-05-november-a/launch.md` and ledger `facts.md`; release note https://app.notion.com/p/3d08b9e014388006af0ac265060d1382; Jira PWEB-22992 and children; UAT sample report captured November 2, 2026. Draft: `workstreams/help-center-overhaul/outputs/drafts/2026-11-02-create-a-listing-performance-report.md`. Notion: https://app.notion.com/p/40c8b9e0143881f989bdee31fd870361 (Draft, created 2026-11-02).

Scored by Claude for Leo Jedynak, 2026-11-02. Scorecard set: September 10, 2026, revision 2.

## Golden questions

| Factor | Result | Note |
|---|---|---|
| 1 disambiguation | Pass | Every reference names the section or control |
| 2 visual_content_text | Pass | Both placeholders carry alt text; the sample screenshot exists in `outputs/drafts/images/` |
| 3 undefined_terms | Pass | PDF, ListTrac, and MLS staff roles defined on first use |
| 4 structured_enumeration | Pass | Steps numbered; the nine numbers and the two activity sections are labeled lists |
| 5 query_answer_symmetry | Pass | Headings name the task and carry the feature name |
| 6 self_contained_sections | Pass | No section points back; the feature name repeats in every section |
| 7 audience_specification | Pass | The access rule is stated in the opening because it gates the workflow (Confirmed, PWEB-23418) |
| 8 entity_distribution | Pass | Feature name in every section |
| 9 semantic_chunk_boundaries | Pass | One topic per section |
| 10 restate_questions | Pass | No tables |
| 11 overview_jtbd | Pass | "Use this article to ..." names five outcomes, sections follow that order |
| 12 instruction_completeness | Fail, pending | Step 3's label and the outcome after the last step are `[confirm]` markers until Cathy D'Onofrio confirms the click path |
| 13 limitations_workarounds | Fail, pending | The dash section gives "create the report again later" as the route forward, pending confirmation that it is the right advice for Baldwin listings |
| 14 numerical_clarity | Pass | No vague quantities |

## Plain language gate

Pass. Terms checked: "record" absent; "lookup" absent; "returns" absent; "navigate" absent; "modal" absent; "tile" absent (the report's on-screen metric boxes are described by what they show). "Impressions" and "Re-Shares" are on-screen section and metric labels the member reads; they are named once where the member meets them and explained by their on-screen definitions.

## Dimension scores (new article only)

| Dimension | Weight | Checks passed | Score |
|---|---|---|---|
| Retrieval signals | 30 | 7 of 7 | 30.0 |
| Chunk independence | 25 | 6 of 6 | 25.0 |
| Answer completeness | 25 | 6 of 7 (check 1 pending the Steps outcome confirm) | 21.4 |
| Fin-parsable formatting | 10 | 8 of 8 | 10.0 |
| Accuracy and confidence | 10 | 5 of 5 | 10.0 |

Total: 96.4. Band: Fin-ready score, gate failed on factors 12 and 13 pending the open confirms. Not ready for `Ready to Transfer` until the confirms are resolved and the release has shipped.

## Fin test questions

| Question | Answered from one section |
|---|---|
| How do I create a listing performance report? | Yes, once the Actions label is confirmed |
| Why does my listing performance report show a dash? | Yes |
| What is the difference between a dash and a 0 on the report? | Yes |
| What does Saved Searches mean on the listing performance report? | Yes |
| Where do the Total Views numbers come from? | Yes |
| Why can't I create a listing performance report for a listing? | Yes, from the opening paragraph's access rule |
| How do I send the listing performance report to my seller? | Partly, pending the share controls confirm |

## Open items

- [confirm: whether the report can also be started from the Search page] (Cathy D'Onofrio; PWEB-23092 says the report appears in the report wizard and can be initiated from Listing Detail)
- [confirm: the exact label in the Actions menu, and any step between selecting it and the finished report] (Cathy D'Onofrio)
- [confirm: whether the PDF downloads or opens in a print preview window] (Cathy D'Onofrio; PWEB-23092 shell generated a direct download)
- [confirm: whether Saved Searches counts only saved searches shared with a client, or every matching saved search] (Erik Tack; PWEB-23401 is To Do, PWEB-23701 In Review)
- [confirm: the common reasons a ListTrac number is unavailable for a Baldwin listing, and whether creating the report again resolves it] (Serena Cheng, Cathy D'Onofrio; ListTrac volume dropped after September 19 and a "Listing is not available in ListTrac" error was logged October 30)
- [confirm: the share and export controls for the report] (Cathy D'Onofrio; the PRD requires share or export to a recipient without a Perchwell account)
- [confirm: whether office name and license numbers print on the report] (Chapman Bettis; the PRD requires them, the sample shows agent name, phone, and email)
- Hold Intercom transfer until the Listing Performance Report is on production for Baldwin and the feature flag `listing_performance_report` is on for Baldwin members.
- Related old row: "ListTrac Integration with Perchwell" (Master Article List, Draft) may be worth cross-linking once it exists in the new database.
- Enable: feature flag `listing_performance_report`; communication day November 5, 2026.
