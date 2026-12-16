# NYC/RLS weekly trends runbook

The NYC/RLS version of the Baldwin weekly trends report: a running Notion page that tracks what NYC/RLS members are saying, asking, and complaining about in Intercom, a weekly review of 20 conversations Perchie answered, and a weekly slides deck. Set up on December 16, 2026 at Kevin's request, with the same rules and format as Baldwin. One scheduled Claude task on Kevin's Mac runs it every Friday.

- **Owner:** Kevin Liang, [kevin.liang@perchwell.com](mailto:kevin.liang@perchwell.com)
- **Notion page:** [NYC/RLS Weekly Trends and Perchie Review Loop](https://app.notion.com/p/4388b9e0143881e7af24c2d6de6e8600), ID `4388b9e0143881e7af24c2d6de6e8600`, a page in the Customer Success Team Space wiki, linked from the NYC/RLS toggle on the team space home page. Also stored as `notion_page_id` in `history.json`. Week pages are created as children of this page.
- **Schedule:** Fridays at 11 PM Eastern (the app adds a few minutes), half an hour or more after the Baldwin run so the runs do not all hit Intercom at once. A report week runs from the previous run's cutoff to this run.
- **Scheduled task:** `rls-trends-friday-collect`. It runs while the Claude desktop app is open; a run missed while the app was closed starts the next time it opens, and its window simply runs longer.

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
| Slides deck title `Baldwin support trends, <label>, <year>` | `NYC/RLS support trends, <label>, <year>`, a copy of the same template in the same folder |
| Chart data tab named `<label>` | A tab named `NYC-RLS <label>` in the same chart data spreadsheet, so it never clashes with a Baldwin tab |
| Number box text `<N> new Baldwin conversations` | `<N> new NYC/RLS conversations` |

## Which conversations count

A conversation is NYC/RLS when its MLS attribute is RLS, or the attribute is blank or "Test / Internal" and it went to the NYC team (11207980), Fin answered it through the "NYC Perchie (AI Automation Chat)" workflow, or REBNY staff sent it (rebny.com). Conversations whose MLS attribute is "Non-Rebny (Streeteasy Tickets/Spam)" are never counted. `collect.py --market rls` applies this rule. Read from the Dec 5 to 11, 2026 week; if a team or workflow is renamed, update `MARKETS` in `collect.py` and this section together.

## Themes

Start from the Baldwin theme list. Agent phone numbers and Missing subdivisions and areas were Baldwin-specific; they stay in the list so the tables line up, and can sit at 0. Add a NYC/RLS theme when 3 or more conversations in a week fit none of the existing ones, as the Baldwin rule says, and add it to `history.json` with 0 for earlier weeks.

## Notes for the next run

None right now.

## Files here

| File | What it is |
|---|---|
| `rls-weekly-trends-runbook.md` | This runbook. The scheduled task reads it on every run. |
| `history.json` | Theme counts, sentiment signals, persisting issues, and each week's `notion_url` and `slides_url`. No member names. |
| `perchie-review.json` | Every week's Perchie review and fixes, with `market` and `artifact_url`. No member names. |
