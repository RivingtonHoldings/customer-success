# How rewritten articles are optimized for Fin

A one-page walkthrough of the checks every rewritten or migrated help center article passes so Fin, the Intercom AI agent, can find the right section and answer from it. It condenses three standards documents: `docs/standards/golden-questions.md`, `docs/standards/fin-readiness-scorecard.md`, and `docs/standards/content-standards.md`. Read those for the full rules; read this to explain the approach to someone in five minutes.

Project lead: Tara Bars, [tara.bars@perchwell.com](mailto:tara.bars@perchwell.com). Fin answer-quality owner: Rafe Petkovic, [rafe.petkovic@perchwell.com](mailto:rafe.petkovic@perchwell.com). Written September 10, 2026, against scorecard revision 2.

## The two layers

Every article is judged twice.

1. **The gate: the 14 golden questions.** Intercom's own Content Readiness factors. Each passes or fails, and one failure means the article is not Fin-ready, whatever its score.
2. **The score: the Fin-readiness scorecard.** A 0 to 100 score across five weighted dimensions. It says how far an article is from the bar and which part of it is holding it back.

Both run on the original article before a rewrite and on the draft after it, so the improvement is measured rather than assumed. A rewrite is not created in Notion until the scorecard has run.

## The 14 golden questions

These are the gate. Every in-scope article must pass all 14 before launch.

| # | Factor | What Fin needs from the article |
|---|---|---|
| 1 | **Disambiguation** | No vague references like "this screen" or "the field shown above." Every reference is self-descriptive. No emoji pointing at images. |
| 2 | **Visual content text** | Every image has descriptive alt text that says what the screenshot shows. A colon followed by an image is not a description. |
| 3 | **Undefined terms** | Abbreviations and product terms are defined on first use: CSV (comma-separated values), 2FA (two-factor authentication). |
| 4 | **Structured enumeration** | Multi-step processes are numbered lists. Lists of items are bullets. "The following:" is always followed by an actual list. |
| 5 | **Query-answer symmetry** | Headings mirror how a member would ask. Task-led headings that carry the feature name pass; bare nouns like "Settings" do not. |
| 6 | **Self-contained sections** | Every section makes sense when Fin retrieves it alone. No "as described above," no "Then..." as an opener. |
| 7 | **Audience specification** | A role is stated where one gates the workflow or changes the behavior. Silence means every member. No unverified "available to everyone" claims. |
| 8 | **Entity distribution** | The feature name repeats in every section so a chunk retrieved alone is still identifiable. Facts do not repeat; only names do. |
| 9 | **Semantic chunk boundaries** | Each section covers one focused topic. Long sections are split with meaningful subheadings. |
| 10 | **Restate questions** | Tables and standalone blocks carry an intro sentence that says what they cover and where they apply. |
| 11 | **Overview JTBD** | The opening states the jobs the reader will accomplish: "Use this article to do Y or understand Z," not "This article covers X." |
| 12 | **Instruction completeness** | Steps run end to end and finish with what happens after the last step: the confirmation, what to expect, what comes next. |
| 13 | **Limitations and workarounds** | Any constraint a member will hit is stated where they meet it, as the route forward. Never "some things aren't supported." |
| 14 | **Numerical clarity** | Every number, limit, and duration is exact. No "some," "a few," or "shortly." Unknown values are asked for, never guessed. |

## The five scorecard dimensions

The scorecard sits on top of the gate. Each dimension is a list of yes or no checks; the dimension score is checks passed divided by checks in the list, times the weight.

| Dimension | Weight | What it measures |
|---|---|---|
| **Retrieval signals** | 30 | Task-focused title, a 120 to 140 character description naming the feature, a "Use this article to..." opening, headings that name what the section answers, and a first sentence that echoes the heading. |
| **Chunk independence** | 25 | Nothing depends on "above" or "then." The feature name appears in every section. One topic per section, two to four sentences per paragraph. No fact stated in more than one section. |
| **Answer completeness** | 25 | Every steps block ends with what happens next. Defaults and system behavior are stated with a "which means" clause. Constraints are the route forward. Numbers are exact. Terms are defined. Related workflows are linked, not re-explained. |
| **Fin-parsable formatting** | 10 | Numbered steps with one action each. Callouts lead with a bold Note, Important, or Tip label, and that is the only bold in the body. No emoji, horizontal rules, HTML, toggles, or em dashes. Every table has an intro sentence. |
| **Accuracy and confidence** | 10 | Every fact traces to release notes, the live article, or a Notion page. Unknowns are marked `[confirm: ...]`, never guessed, and a hedged source is never strengthened. No marketing adjectives. No legacy platform is named. Verbs name what the member does. |

## Bands

| Score | Band | What happens |
|---|---|---|
| 90 to 100 | Fin-ready | Cosmetic fixes at most. Moves to Ready to Transfer, if the gate also passes. |
| 75 to 89 | Ready with fixes | Apply the listed fixes before transfer. |
| 50 to 74 | Needs rewrite | Fin may find it but will answer from incomplete sections. Rewrite against the standard. |
| 0 to 49 | Not retrievable as written | Rewrite from the template. |

An article in the Fin-ready band that fails a golden question is held until the factor passes.

## Say each fact once

The rule that most changed the first migration test. The feature name repeats so chunks are identifiable, but the fact itself has one home. Other sections link to that home instead of restating it, which means Fin never has two slightly different versions of the same answer to choose between.

## Fin test questions

Every scorecard carries five to eight questions written the way a member would type them into chat, with a record of whether the old and the new article each answer from a single section. After the article is transferred, the team pastes these into Fin's test mode, which means the scorecard predicts Fin's behavior and the test run checks the prediction.

## Where the results live

One QA file per article at `workstreams/help-center-overhaul/qa/`, holding the golden questions table, the dimension scores before and after, the band, the Fin test questions, and every open `[confirm: ...]` marker. No member identifiers ever appear in a QA file.
