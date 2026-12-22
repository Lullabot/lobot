---
name: daily-board
description: Publish, refresh, and open the daily board, a read-only page of what the PM needs to know today. Use on the PM's first session of the day and for "start the day", "what do I need to know today?", or "show me the daily board".
---

# Daily board

## Why

PMs start every day the same way: what changed, what's waiting on them, what's due. Asking in chat gives a different answer each time and costs a round trip. The daily board answers it on one screen, the same way every day.

It is read only; records are changed on the review desk (tracker-pages skill). The weekly board (weekly-board skill) gives the shape of the week; this board is today only.

## Needs

Publishing, refreshing, and the rules every Lobot page follows are in `.ai/general/pages.md`; read it first. This skill adds what goes on the board and when. Without a hosted page, give the same sections in chat, briefly.

## What's on it

Each section reads the records and the tools named below only; the board adds no facts of its own. A section with nothing to read from is left out, never guessed. Keep each section to what matters today, most urgent first.

| Section (`board/<id>`) | From | What goes in |
|---|---|---|
| `journal` (Last session) | The journal skill's catch-up of the latest `docs/journals/` entry | `stat`: that entry's date. `summary`: what was done, decided, and left open, in two or three lines |
| `transcripts` (Transcripts) | The drive-sources check of every source with a `handler` (meeting transcripts, and Meeting Notes folders that take Gemini notes); `docs/transcripts/raw/`; `docs/meetings/` | `stat`: how many are waiting. `items`, oldest meeting first: transcripts in Drive not yet in `processed` (`when` the meeting date, linked to the file), raw transcripts in `docs/transcripts/raw/` with no cleaned copy in `docs/transcripts/`, and meeting notes still `review: open`, or `status: draft` with no `review` field (`when` "Records to review", linked to the review desk). Leave the document out when there are none and nothing is mapped |
| `drive` (Drive changes) | The drive-sources check of `reference` and `deliverable` files | Files whose `modifiedTime` is later than their latest `processed` entry, newest first, each linked to the file, `when` the date and time it changed. Mark `tone: warn` on those changed after the previous board (`meta/info.previous`); the rest are older changes still unreviewed. `meta` says whose change it likely is, from the file's `viewedByMeTime` (the PM's own last view; the Drive connector's search returns it, its file metadata doesn't): "Changed by someone else since you last opened it" when `modifiedTime` is later than `viewedByMeTime` or the PM has never opened the file, "You've seen this version" otherwise. Nobody can edit a file without opening it, so the first means someone else made the last change, unless the last change was Lobot's own (an edit it made and recorded); don't count those. The connector doesn't give the person's name, so never guess one |
| `waiting` (shown as counts across the top) | The review desk's database, after this session's sync | `counts`: a list of `{label, count, link, hot}`, one per review desk tab with something waiting (Lucy's proposals, questions for you, questions for others, my tasks, decisions, checklists), each linked to the review desk (its link opens the desk, not a tab: claude.ai doesn't pass `#tab` through, so the label names the tab). `hot: true` on proposals and questions for you. Leave the document out when there's no review desk |
| `tasks` (Today's tasks) | `docs/tasks.yaml` (after the start-of-session routine brought it in step with the PM's task manager) | The PM's own open or waiting tasks due today or earlier, overdue first, `ref` the task ID, linked to the task in the PM's task manager when it has one, otherwise to the review desk |
| `questions` (Questions) | `docs/questions.yaml` | Open questions with `priority: high`, or with `needed_by` today, tomorrow, or past, for the PM and for others, high priority first; `meta` says who answers it. Link to the ticket it's logged on, otherwise to the review desk |
| `sprint` (Sprint) | The tracker in `.ai/project/tickets.md`: Jira `jira.py sprint SPACE --stale DAYS` (jira skill); GitHub, the board's current iteration (github skill, "Current sprint") | `stat`: the sprint's name and days left. `items`: tickets that are blocked, then those with no update within the stale threshold in `.ai/project/tickets.md` (default 7 days), each linked to the ticket. Leave the document out when the project has no tracker, the board has no sprints, or the tracker can't be reached from this session (say so once in chat, not on the board) |
| `risks` (Risks) | `docs/risks.yaml` | Risks raised since the previous board (`meta/info.previous`), or with a dated update since then, highest severity first, linked to the review desk |
| `lobot` (Lobot update) | The lobot skill's version check ("Checking for a new version") | Only when `state: behind`. `stat`: the new version. `summary`: "You're on X, updated N days ago. Say \"update Lobot\" to see what it brings." `link`: https://github.com/Lullabot/lobot/releases, `linkLabel` "Release notes". Delete the document otherwise |
| `meetings` (Today's meetings) | A calendar connector, only when the session has one | Today's meetings, `when` the start time in the PM's timezone. Leave the document out when there's no calendar connector, without mentioning it |

## The page's data

The template is `templates/daily.html` in this skill's folder. Its database has two collections:

- **`board`**, one document per section, ID the section's key above. Each document has an optional `summary` (a few lines), `stat` (a short figure beside the heading), and `items`, a list of `{text, ref, when, tone, link, meta}`: `ref` is a record or ticket ID, `when` a short date or state ("Overdue · Nov 2", "Needed tomorrow", "Blocked"), `tone` is `crit` (overdue, blocked, high), `warn` (due today, needed tomorrow, stale), or `calm`, `link` is where the PM acts on it, and `meta` one line of context. Keep each section to what matters today, most urgent first; the page shows six items and "and N more" (`moreLink` sends that to the full list).
- **`meta/info`**: `date` (today, in the PM's timezone), `at` (when it was written), and `previous` (the `at` it replaced, read before writing; empty on the first board), so "since the last board" means since the PM's last morning, however many days ago that was. The page warns the PM when its date isn't today. Records in Sheets (`.ai/general/records-in-sheets.md`) are read from their Sheets, and their items link there.


## Publish the board

As `pages.md`, "Publish a page": the template is `templates/daily.html`, copied to `tmp/daily-board.html`, with `{{PROJECT_NAME}}` to fill; its row in the "This project" table is "Daily board".

## Refresh and open

As `pages.md`, "Refresh and open", with these specifics:

1. **Gather each section** as "What's on it" says, after the rest of the start-of-session routine (the tasks sync, the catch-up brief, and the tracker-pages sync). Read `meta/info.at` first: it becomes `previous`.
2. **The batch** sets every section document, deletes any section that no longer applies (so the page doesn't show yesterday's), and sets `meta/info`.
3. **The one line** names what stands out, for example "2 tasks overdue, 1 ticket blocked, sprint ends Friday".

**When.** In the start-of-session routine, on the PM's first session of the day (`meta/info.date` isn't today). Skip it when the weekly board was refreshed or opened in the routine today: on the first workday of a week the weekly board is the default, and the daily board waits for the next day unless the PM asks for it. Later sessions don't reopen it unless the PM asks ("start the day", "what do I need to know today?", "show me today"); then refresh it first if a record on it changed.

## Rules

The page rules in `.ai/general/pages.md` apply.
