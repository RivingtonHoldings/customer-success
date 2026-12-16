# CRMLS weekly trends runbook

The CRMLS version of the Baldwin weekly trends report: a running Notion page that tracks what CRMLS members are saying, asking, and complaining about in Intercom, a weekly review of 20 conversations Perchie answered, and a weekly slides deck. Set up on December 16, 2026 at Kevin's request, with the same rules and format as Baldwin. One scheduled Claude task on Kevin's Mac runs it every Friday.

- **Owner:** Kevin Liang, [kevin.liang@perchwell.com](mailto:kevin.liang@perchwell.com)
- **Notion page:** [CRMLS Weekly Trends and Perchie Review Loop](https://app.notion.com/p/4388b9e0143881938f28c5acc1beb841), ID `4388b9e0143881938f28c5acc1beb841`, a page in the Customer Success Team Space wiki, linked from the CRMLS toggle on the team space home page. Also stored as `notion_page_id` in `history.json`. Week pages are created as children of this page.
- **Schedule:** Fridays at 10:30 PM Eastern (the app adds a few minutes), half an hour or more after the Baldwin run so the runs do not all hit Intercom at once. A report week runs from the previous run's cutoff to this run.
- **Scheduled task:** `crmls-trends-friday-collect`. It runs while the Claude desktop app is open; a run missed while the app was closed starts the next time it opens, and its window simply runs longer.

## How this report relates to the Baldwin one

Everything in the Baldwin runbook, `workstreams/support-ops/baldwin-weekly-report/baldwin-weekly-trends-runbook.md`, applies here: "The Notion page", "Rules for every run", "Themes", "Weekly run" steps 1 to 12, and "Perchie review loop". The slides follow `.claude/skills/baldwin-weekly-trends/SKILL.md`, "Slides steps". Read both in full on every run, then make only the substitutions below. When the Baldwin runbook changes a rule or the format, this report follows it.

| Baldwin runbook says | Use here |
|---|---|
| Baldwin | CRMLS |
| `baldwin-weekly-report/history.json`, `perchie-review.json` | `crmls-weekly-report/history.json`, `crmls-weekly-report/perchie-review.json` |
| Staging folder `confidential/baldwin-weekly-report/` | `workstreams/support-ops/confidential/crmls-weekly-report/` (git-ignored) |
| `collect.py --start ...` | `python3 -I workstreams/support-ops/baldwin-weekly-report/collect.py --market crmls --start ...` (the scripts are shared and stay in the Baldwin folder) |
| MLS staff (baldwinrealtors.com) | CRMLS staff (crmls.org). Their ratings never count toward sentiment, the same as Baldwin. |
| Perchie, the Baldwin Fin workflow | Perchie (Fin), through the CRMLS - Joshua Tree workflow |
| Help center mirror `docs/help-center/baldwin/` | `docs/help-center/crmls/` (the CRMLS mirror) |
| Paragon (the `paragon` field, "name Paragon when members do") | Matrix. The `paragon` field means the member named their legacy platform. Week pages never name a legacy platform unless the member did. |
| The Baldwin Bible | Not used: there is no CRMLS equivalent. |
| Perchie Review Loop results page | The artifact in `perchie-review.json` `artifact_url` (its own page, not the Baldwin one) |
| Slides deck title `Baldwin support trends, <label>, <year>` | `CRMLS support trends, <label>, <year>`, a copy of the same template in the same folder |
| Chart data tab named `<label>` | A tab named `CRMLS <label>` in the same chart data spreadsheet, so it never clashes with a Baldwin tab |
| Number box text `<N> new Baldwin conversations` | `<N> new CRMLS conversations` |

## Which conversations count

A conversation is CRMLS when its MLS attribute is CRMLS, or the attribute is blank or "Test / Internal" and it went to a CRMLS team (12008067, 12008058), Fin answered it through the "CRMLS - Joshua Tree | Support Workflow", or CRMLS staff sent it (crmls.org). `collect.py --market crmls` applies this rule. Read from the Dec 5 to 11, 2026 week; if a team or workflow is renamed, update `MARKETS` in `collect.py` and this section together.

## Themes

Start from the Baldwin theme list. Agent phone numbers and Missing subdivisions and areas were Baldwin-specific; they stay in the list so the tables line up, and can sit at 0. Add a CRMLS theme when 3 or more conversations in a week fit none of the existing ones, as the Baldwin rule says, and add it to `history.json` with 0 for earlier weeks.

## Notes for the next run

None right now.

## Files here

| File | What it is |
|---|---|
| `crmls-weekly-trends-runbook.md` | This runbook. The scheduled task reads it on every run. |
| `history.json` | Theme counts, sentiment signals, persisting issues, and each week's `notion_url` and `slides_url`. No member names. |
| `perchie-review.json` | Every week's Perchie review and fixes, with `market` and `artifact_url`. No member names. |
