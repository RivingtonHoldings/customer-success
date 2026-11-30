# CLAUDE.md

Guidance for Claude Code when working in this repository.

## What this repo is

The shared Claude Code workspace for the Perchwell Customer Success team. Tara, Kelly, Rafe, Jeff, and Leo use it from the Claude Code desktop app to write and maintain help center content, mine member questions, and keep the Intercom help centers in good shape for Fin. Nobody on the team is an engineer; treat every user as a support writer, not a developer.

Notion and Intercom are provided by claude.ai connectors, not by anything in this repo. Each teammate connects them once in claude.ai under Settings, then Connectors. If a Notion or Intercom tool is missing from a session, the teammate has not connected it yet; say so in plain language and point them at the README. Do not look for an `.mcp.json` and do not create one. The exact tool names live in `docs/connector-tools.md`.

## Perchwell quick reference

- **Product:** Perchwell is the MLS platform members use to search listings, enter and manage listings, run reports, and collaborate with clients. One codebase, web and mobile at full parity.
- **Members:** Real estate agents, brokers, brokerage admins, MLS staff, and invited clients. "Member" is the word for a person using Perchwell through their MLS.
- **In scope for this project:** Baldwin (cut over from Paragon on August 3, 2026) and CRMLS (cutover upcoming, migration source being confirmed).
- **Features members ask about most:** Search and SearchWell (natural language search), Add/Edit (listing entry), Saved Searches and alerts, Hotsheets, Tags, Client collaboration, Reports and CMAs, Print and Export CSV, Dashboard widgets, Contacts and the MLS roster, Mobile.
- **Support surfaces:** Help centers on support.perchwell.com (one per MLS), Intercom chat and email, and Fin, the Intercom AI agent that answers from help center articles.

Full support-writing reference, glossary, and terminology rules: `docs/product-context.md`.

## Support voice

Two registers. Pick the one that matches the artifact.

### Help center articles

Matter-of-fact and instructional. The reader is a busy real estate professional who wants the answer, not a pitch.

- Second person, imperative. "Click **Actions**," not "You can click Actions."
- One action per numbered step. Never combine a click, a tab, and a scroll in one step.
- Name the exact UI element the reader sees, spelled the way the screen spells it, and leave it plain. Nothing in an article body is bold except the callout labels and the `**Description:**` line.
- Write the word a member would type: "listing, agent, or contact", not "record". Members search with the words they know, so a word an agent would not say is also a word Fin cannot match them on. The do-not list is in `docs/standards/content-standards.md`.
- Screenshot placeholders on their own line, carrying the alt text the image will use: `> Screenshot placeholder: the Actions menu with Print highlighted | Alt text: The Actions menu open with Print highlighted`.
- State defaults, limits, and anything that cannot be undone.
- No marketing adjectives. Describe what the feature does, not how great it is.

### Conversation replies and macros

Friendly and competent. The member may be brand new to Perchwell and not technical, so walk them through one click at a time as if helping someone print a document over the phone.

- Warm opening that answers the question in the first sentence.
- Plain words, short sentences, "you can" is fine here.
- Say where on the screen the element sits ("on the upper right").
- Close with one short invitation to follow up.

### Rules for both registers

- Never use em dashes. Use commas, periods, colons, or semicolons.
- Never use horizontal rules in output files.
- Translate system terms into what the member sees with a "which means" clause. "Fin reads from published articles only, which means a draft article will not change Fin's answers."
- Hedge predictions about member behavior. "Members may ask" beats "members will ask."
- Pair every "don't say X" with "say Y instead."
- Articles never name a legacy platform. Members came from different systems depending on their MLS, and one article serves several, so write "a legacy platform" and keep the legacy feature name the member would recognize: "Members who came from a legacy platform may know the Universal Search Bar as Power Search." Conversation replies and macros are one exception; you know which MLS you are talking to, so name their platform. Then vs. Now articles are the other: each MLS has its own Then vs. Now collection, so a Baldwin Then vs. Now article names Paragon, as in "In Paragon, this was called Power Search." Never "old system," "retired," or "sunsetted."

## Operational doc conventions

For runbooks, Q&A docs, project status pages, and anything staff-facing:

- Roles and contacts at the top, with title and hyperlinked email on first mention: `[support@perchwell.com](mailto:support@perchwell.com)`, never backticks.
- Scenario labels A, B, C when a question has more than one root cause, each with its own member-facing snippet.
- Audience-named blocks: "Internal note" for staff only, "Email snippet" for member-facing text, "Context and escalation" back to staff. Avoid vague labels like "Short answer."
- Lead with what the doc is, not what it is not.

## The three systems

| System | Role | Who writes there |
|---|---|---|
| This repo | Standards, automations (skills), and a read-only mirror of the Intercom articles | Claude, on the teammate's behalf |
| Notion | Collaborative review layer. Drafts go here for the team to comment on and approve | Claude creates and updates draft pages freely |
| Intercom | Production. What members see and what Fin reads from | Humans publish. Claude pushes drafts only under the rules below |

Once a draft has a Notion page, Notion is the working copy, because reviewers edit there. Before editing or relying on a draft's repo copy in `outputs/drafts/`, compare it with the Notion page and sync it if they differ.

## Write rules, as a ladder

Each rung requires more than the one before it.

1. **Notion draft pages:** created and updated freely. No confirmation needed beyond the normal "here is what I am about to create" summary.
2. **New Intercom articles:** pushed only after the Notion draft is approved, and always in `draft` state. Publishing is a human action inside Intercom. Claude never sets an article to published.
3. **Updates to live Intercom articles:** require all four of these, every time:
   - a full before-and-after diff shown in the conversation,
   - explicit confirmation per article. "Yes to all" is not accepted; ask again for each one,
   - an entry in `docs/help-center/changelog.md`,
   - a mirror re-sync with `/sync-help-center` afterward.
4. **Never:** Claude does not write conversations, contacts, companies, or macros in Intercom. Macros are drafted in the repo and a human creates them in Intercom.

Pushes are on as of September 17, 2026. `/port-to-intercom` is the only path that writes to Intercom (`/publish` is a wrapper that shows a plain-language preview and then runs it per MLS, with no write path of its own): it checks its preconditions first and refuses when one fails (the Notion row must be on `Ready to Transfer`, so set a live article's row back to it before an update), and it closes the loop by moving the Notion row to `Live in Intercom`. Rung 3's four conditions apply on every update, with no batching. The Intercom article write tools are on the ask list in `.claude/settings.json` so they always prompt; that list names each connector by server ID, and the ID differs per teammate, so a teammate whose session prompts by default adds theirs. Everything else runs without permission prompts: file edits, shell commands, web reads, and Notion page writes are pre-approved in the same file, which means the Intercom article write tools and Notion deletes are the only prompts left, and each one goes to whoever is running the session.

## The Baldwin Bible

[The Baldwin Bible](https://app.notion.com/p/6658b9e0143882d2a99281e520bbb6f6) is the team's internal Notion notebook on Baldwin: known issues, workarounds, ticket status, and what members have been told before. Use it as a supplement, never as the primary source.

- Answer Baldwin questions from the help center mirror (`docs/help-center/baldwin/`) and `docs/product-context.md` first. Those reflect what members and Fin see.
- Then check the relevant Bible chapter for supporting evidence or advice: a known bug, an open ticket, a workaround, or an earlier answer given to members. Name the chapter when you use it.
- When the Bible and a help center article disagree, point out the difference rather than picking one. An entry marked open, unconfirmed, or "confirm before telling a member" is not a confirmed answer.
- The Bible is internal. Its Slack, Jira, Intercom, and Fathom links never go into articles, macros, or member replies.
- Only Kevin edits the Bible. In anyone else's session, Claude reads it but never writes to it, even though Notion page writes are pre-approved in `.claude/settings.json`. If something looks wrong or out of date, Claude drafts the suggested change and tells the teammate to send it to Kevin.

## Privacy

Member names, emails, phone numbers, and addresses never appear in committed files. Raw conversation excerpts, exports, and anything quoting a member verbatim go in a `confidential/` folder, which is git-ignored. Before saving any file outside `confidential/`, strip identifiers and replace them with neutral placeholders like "the member" or "[email]". When in doubt, put it in `confidential/`.

## Git

Teammates never run git. Claude does it for them:

- At session start, offer to pull the latest from main (`/setup-check` does this).
- At session end, offer to commit and push, with a one-line message describing the work.
- Before committing, check `git status` for anything under a `confidential/` folder or anything containing a member name or email, and leave it out.
- Another session may be editing the same files. Before committing, diff any shared file, the standards especially, for lines its edits and yours have cross-wired. Commit only your own files, and say so when a shared file carries someone else's uncommitted changes.

## Knowledge management

This repo is the team's second brain for help center work. Keep it useful for someone picking the work up cold.

- **Ask before writing to team docs.** At the end of a conversation, summarize what seems worth capturing and let the user decide.
- **Keep docs current, not cumulative.** Update the existing file. Remove stale information instead of stacking new paragraphs on old ones.
- **Separate instructions from facts.** `CLAUDE.md` files hold goals, rules, and tone. `docs/` folders hold facts, status, contacts, and decisions.
- **Never read an `outputs/` folder unless asked.** Outputs are deliverables, not context.
- **Where things go:** cross-team rules in this file; project rules in the workstream `CLAUDE.md`; facts in the workstream `docs/`; reusable procedures in `.claude/skills/`; personal Claude memory stays outside the repo.

## Repository structure

- `README.md` - Ten-minute setup guide for a teammate who has never used a terminal.
- `docs/product-context.md` - Support-writing reference: what Perchwell is, features, glossary, terminology rules.
- `docs/connector-tools.md` - Exact Notion and Intercom tool names from the claude.ai connectors. `settings.json` references these.
- `docs/standards/` - Content standards, Fin labeling strategy, the golden questions (Intercom's 14 content readiness factors every article must pass), and the Fin-readiness scorecard that scores an article 0 to 100 on top of them. The skills read these before drafting.
- `docs/help-center/baldwin/` and `docs/help-center/crmls/` - Read-only mirror of the live Intercom help centers, one markdown file per article, refreshed by `/sync-help-center`.
- `docs/help-center/changelog.md` - One line per change to a live article.
- `docs/build-log.md` - How this repo was built and every judgment call made along the way.
- `workstreams/help-center-overhaul/` - The September 2026 standardization project. Has its own `CLAUDE.md`, plus `docs/`, `audit/`, `qa/` (one scorecard per article), `fin-reports/`, `outputs/`, and `confidential/`. Archive after October 2, 2026.
- `workstreams/support-ops/` - Evergreen support content that outlives any project: macro drafts and their index.
- `.claude/skills/` - Shared skills: setup-check, sync-help-center, article-draft, article-rewrite (also migrates an old Master Article List page into the new Notion database and scores it), port-to-intercom, publish (preview, then port to Baldwin, CRMLS, both, or all ready MLSs), rename-drive-images, baldwin-weekly-trends (the weekly Baldwin trends Notion page and slides), intercom-macros, humanizer, skill-creator, learn-and-update-repo.
- `.claude/commands/` - One slash command per skill.
- `.claude/settings.json` - Shared permissions: connector reads and Notion page writes are allowed, Intercom article writes always prompt, conversation writes are denied.

**Working in a workstream:** open the repo root in the Claude Code desktop app. Claude reads this file plus the workstream `CLAUDE.md` when it works inside that folder.
