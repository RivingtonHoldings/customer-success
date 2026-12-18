# Support ops

Evergreen support content that outlives any single project. Nothing here has an end date.

## What lives here

- `baldwin-weekly-report/` - Runbook (`baldwin-weekly-trends-runbook.md`), scripts, and theme history for the weekly Baldwin trends Notion page (one child page per week) and that week's slides deck, built by the `/baldwin-weekly-trends` skill, which a cloud scheduled task runs every Friday at 10 PM Eastern (moved from Kevin's Mac on December 18, 2026; "Cloud runs" in the runbook covers how a run saves its history). Its staging data goes in `confidential/`. Its scripts (`collect.py --market`, `notion_page.py`, `perchie_page.py`) are shared with the CRMLS and NYC/RLS reports, so a change there affects all three.
- `crmls-weekly-report/` and `rls-weekly-report/` - The CRMLS and NYC/RLS versions of the Baldwin weekly trends report, set up December 16, 2026 with the same rules and format. Each holds a runbook that lists only what differs from the Baldwin runbook, plus its own `history.json` and `perchie-review.json`. Each has its own Notion page, Perchie results page, weekly slides deck, and cloud scheduled task (CRMLS Fridays 10:30 PM, NYC/RLS Fridays 11 PM Eastern). Staging data goes in `confidential/crmls-weekly-report/` and `confidential/rls-weekly-report/`.
- `macros/` - Paste-ready Intercom macro drafts, one file per feature, named `YYYY-MM-DD-<feature-slug>-macros.md`. Every file is listed in `macros/README.md`, which is the index the `/intercom-macros` skill reads before drafting so it updates an existing macro instead of duplicating it.

## Rules

- Claude never creates, edits, or deletes macros in Intercom. Drafts are saved here; a teammate creates the macro in Intercom by hand (New macro, paste, set availability, save).
- Macros use the conversation register from the root `CLAUDE.md`: friendly, one click at a time, screenshot placeholders telling the teammate what to capture.
- When a macro references a help center article, link the public URL from the mirror in `docs/help-center/`. If the article is not in the mirror, run `/sync-help-center` first or leave a `[link: <article title>]` placeholder.
- Keep the index current. A macro that is retired in Intercom gets its line removed here, not marked "old."
