# NYC/RLS weekly trends runbook

The NYC/RLS version of the Baldwin weekly trends report: a running Notion page that tracks what NYC/RLS members are saying, asking, and complaining about in Intercom, a weekly review of 20 conversations Perchie answered, and a weekly slides deck. Set up on December 16, 2026 at Kevin's request, with the same rules and format as Baldwin. One cloud scheduled task runs it every Friday.

- **Owner:** Kevin Liang, [kevin.liang@perchwell.com](mailto:kevin.liang@perchwell.com)
- **Notion page:** [NYC/RLS Weekly Trends and Perchie Review Loop](https://app.notion.com/p/4388b9e0143881e7af24c2d6de6e8600), ID `4388b9e0143881e7af24c2d6de6e8600`, a page in the Customer Success Team Space wiki, linked from the NYC/RLS toggle on the team space home page. Also stored as `notion_page_id` in `history.json`. Week pages are created as children of this page.
- **Schedule:** Fridays at 11 PM Eastern (the app adds a few minutes), half an hour or more after the Baldwin run so the runs do not all hit Intercom at once. A report week runs from the previous run's cutoff to this run.
- **Scheduled task:** a cloud scheduled task, "NYC/RLS weekly trends (cloud, Friday 11 PM)", listed at [claude.ai/code/routines](https://claude.ai/code/routines). It runs from the GitHub copy of this repo with Kevin's laptop off, following "Cloud runs" in the Baldwin runbook. Moved from the Mac task `rls-trends-friday-collect` on December 18, 2026; that task is paused and must stay paused while the cloud task is on.

## How this report relates to the Baldwin one

Everything in the Baldwin runbook, `workstreams/support-ops/baldwin-weekly-report/baldwin-weekly-trends-runbook.md`, applies here: "The Notion page", "Rules for every run", "Themes", "Weekly run" steps 1 to 12, and "Perchie review loop". The slides follow `.claude/skills/baldwin-weekly-trends/SKILL.md`, "Slides steps". Read both in full on every run, then make only the substitutions below. When the Baldwin runbook changes a rule or the format, this report follows it.

| Baldwin runbook says | Use here |
|---|---|
| Baldwin | NYC/RLS |
| `baldwin-weekly-report/history.json`, `perchie-review.json` | `rls-weekly-report/history.json`, `rls-weekly-report/perchie-review.json` |
| Staging folder `confidential/baldwin-weekly-report/` | `workstreams/support-ops/confidential/rls-weekly-report/` (git-ignored) |
| `collect.py --start ...` | `python3 -I workstreams/support-ops/baldwin-weekly-report/collect.py --market rls --start ...` (the scripts are shared and stay in the Baldwin folder) |
| MLS staff (baldwinrealtors.com) | REBNY / RLS staff (rebny.com). Their ratings never count toward sentiment, the same as Baldwin. |
| Perchie, the Baldwin Fin workflow | NYC Perchie (Fin), through the NYC Perchie (AI Automation Chat) workflow |
| Help center mirror `docs/help-center/baldwin/` | no local mirror: the NYC help center is not mirrored in this repo, so reviewers check Perchie's answer with the Intercom read-only tools `search_articles` and `get_article`, and name the article by title and id |
| Paragon (the `paragon` field, "name Paragon when members do") | the legacy platform the member names. The `paragon` field means the member named their legacy platform. Week pages never name a legacy platform unless the member did. |
| The Baldwin Bible | Not used: there is no NYC/RLS equivalent. |
| Perchie Review Loop results page | The artifact in `perchie-review.json` `artifact_url` (its own page, not the Baldwin one) |
| Slides deck title `Baldwin support trends, <label>, <year>`, copied from the Baldwin template | `NYC/RLS support trends, <label>, <year>`, copied from the enhanced template; see "Slides (enhanced format)" below |
| Chart data tab named `<label>` | A tab named `NYC-RLS <label>` in the same chart data spreadsheet, so it never clashes with a Baldwin tab |
| Number box text `<N> new Baldwin conversations` | `<N> new NYC/RLS conversations` |

## Which conversations count

A conversation is NYC/RLS when its MLS attribute is RLS, or the attribute is blank or "Test / Internal" and it went to the NYC team (11207980), Fin answered it through the "NYC Perchie (AI Automation Chat)" workflow, or REBNY staff sent it (rebny.com). Conversations whose MLS attribute is "Non-Rebny (Streeteasy Tickets/Spam)" are never counted. `collect.py --market rls` applies this rule. Read from the Dec 5 to 11, 2026 week; if a team or workflow is renamed, update `MARKETS` in `collect.py` and this section together.

## Themes

Start from the Baldwin theme list. Agent phone numbers and Missing subdivisions and areas were Baldwin-specific; they stay in the list so the tables line up, and can sit at 0. Add a NYC/RLS theme when 3 or more conversations in a week fit none of the existing ones, as the Baldwin rule says, and add it to `history.json` with 0 for earlier weeks. RLS rejections and sync errors was added this way in the first week (Dec 5 to 11, 2026): REBNY rejection notices, sync errors, and missing listing violations.

**Compact Trends table (Kevin, December 16, 2026):** in the Trends spec, the Themes table lists only themes with at least one conversation in one of the weeks shown, in the history's theme order with Other last. A theme at 0 in every week shown is left out of the table but kept in `history.json`. The one-line `p` under "Trends across weeks" says so: "Only themes with at least one conversation in the weeks shown are listed."

## Slides (enhanced format)

Agreed with Kevin on December 16, 2026: the NYC/RLS deck uses the cleaner design that Google Slides' "Enhance this slide" gave the Dec 5 to 11 decks (dark slides, rounded cards behind each chart, white Inter text, mint accent, a Key Observations slide with four icon cards). This section replaces the skill's slides steps 3 and 4 and the "Placeholder object IDs" table; steps 1, 2, 5 and 6 still apply.

- **Template:** [Support trends template, enhanced (CRMLS and NYC/RLS)](https://docs.google.com/presentation/d/1kpI5zEvWwGADs063cH1D0Emtv1zKTA9lKTWDbftwXDM/edit), ID `1kpI5zEvWwGADs063cH1D0Emtv1zKTA9lKTWDbftwXDM`, in the same Drive folder as the old template. Never edit it. Its text holds placeholders: `{{COUNT}}`, `{{LABEL}}`, `{{PRIOR}}` in the Weekly Volume number box, and `{{OBS1}}` to `{{OBS4}}` in the four Key Observations cards.
- **Requests:** after `slide_data.py data`, run
  `python3 -I workstreams/support-ops/baldwin-weekly-report/deck_shapes.py --data <staging>/<date>-slide-data.json --market "NYC/RLS" --obs "<line 1>" "<line 2>" "<line 3>" "<line 4>" > <staging>/<date>-enhanced-req.json`.
  The four lines are the week's top three macro-trends and one sentiment line, each 45 characters or fewer, no names, no em dashes.
- **Fill:** copy the template with Drive `copy_file` (title `NYC/RLS support trends, <label>, <year>`), send the `text` batch (replaceAllText only, no guard), then the `daily`, `trend` and `types` batches, each in its own `update_presentation` call guarded by a fresh `revisionId`.
- **What the script does:** draws conversations per day as columns with the busiest day in mint, request types as bars, and the top themes as paired bars (earlier week gray, this week blue) listing only themes with a conversation in either week, at most five. With no earlier week it draws this week alone.
- **Check:** read the copy; no text may still contain `{{`, and the `daily_*`, `trend_*` and `types_*` shapes must exist. Do not run "Enhance this slide"; the template already has the design.

## Notes for the next run

None right now.

## Files here

| File | What it is |
|---|---|
| `rls-weekly-trends-runbook.md` | This runbook. The scheduled task reads it on every run. |
| `history.json` | Theme counts, sentiment signals, persisting issues, and each week's `notion_url` and `slides_url`. No member names. |
| `perchie-review.json` | Every week's Perchie review and fixes, with `market` and `artifact_url`. No member names. |
