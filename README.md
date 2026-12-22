# Lobot

## What is Lobot?

Lobot is Lullabot's shared toolkit for running a project with an AI assistant. It gives the assistant a consistent way of working on every project: what to keep track of, where to write it down, and how to help a PM day to day.

Each project gets its own **Project Brain**: one folder that holds Lobot plus everything about that project, from people and decisions to meeting notes and a daily journal. Because it all lives in plain files rather than in someone's chat history, a PM who joins partway through can open the folder and pick up where the last one left off.

Lobot works with Claude Code, Claude Cowork, and any other assistant that can read a folder.

**See everything Lobot includes at [lullabot.github.io/lobot](https://lullabot.github.io/lobot/).**

## What is included?

### Skills

Things the assistant knows how to do. You can ask for them by name, but usually the assistant reaches for them on its own.

| Skill | What it does for you |
|---|---|
| **Transcript cleanup** | Cuts the small talk and anything sensitive (health, HR, other clients, passwords read aloud) from a transcript, drops filler words, and leaves one timestamped paragraph per speaker. You approve the cuts. Only the cleaned copy is committed; the raw transcript stays on your computer. |
| **Meeting notes** | Turns a meeting transcript into notes with a summary, action items, and flags, and suggests the decisions, tasks, and risks that came out of it. |
| **Drive sources** | Maps the project's shared Google Drive against Lullabot's standard layout (offering to create what's missing), checks it for new transcripts and changed documents, and reads them straight from Drive so you no longer export them by hand. |
| **Decision log** | Records what was decided, why, who drove it, and who approved it, and tracks what is still waiting on approval. |
| **Questions log** | Keeps one list of the questions only you can answer (a surname, who owns something, whether a SOW is signed), so you can answer them in a batch and the assistant files each answer where it belongs, plus the product and technical questions the work is waiting on from others, with who answers each and when it's needed by. Each question has a priority, so you can work through the most important ones first, a chunk at a time. |
| **Risk tracker** | Keeps the project's risks with how severe they are, who confirmed them, what happens next, and a dated history of how each one developed. |
| **Task list** | Keeps your own one-off actions from meetings and documents in one list, with due dates, so you can see what's late. What others owe you is tracked as questions, tickets, or risk next steps. |
| **Todoist** | If Todoist is where you keep your to-do list, files your approved tasks there, set up your way (project, sections, labels, priorities, deadlines), and keeps the Project Brain's copy in step with everything you change there, so the list stays with the project if you hand it off. |
| **Work breakdown** | Lays out what the team will build, site by site and area by area, from the dossier, meetings, and email, with each item's goal, scope, open questions, and sources. Keeps it current as new material arrives, and you mark which items are ready to become tickets. |
| **Tracker pages** | Gives you a working page for the risk tracker, decision log, RACI matrix, questions log, and kickoff checklist (in Claude, as an artifact), plus a review desk: one page with a tab for everything that needs you (Lucy's proposals, questions, your tasks, what others owe, risks, pending decisions, checklists). The assistant opens the review desk after processing a transcript or file. Change things there; the assistant files your changes into the Project Brain. |
| **Dashboard** | Gives you one page (in Claude, as an artifact you can pin) with a tab for each daily tool: Home (today or this week), People with their RACI roles, questions, tasks, risks, the decision log, the glossary, and Agents, where you decide on ways Lobot thinks its agents could do better. Lucy's proposals wait at the top of the tab they change, so you decide them next to the record instead of in one long list. Record cards take feedback: fix it, archive it, teach the agent, or report it to Lobot. Each tab shows its source and when it was refreshed; Todoist tasks and records in Google Sheets refresh on the page, and the rest refresh whenever the assistant processes something. It sits alongside the review desk and boards for now. |
| **Weekly board** | Lays out the week on one page (in Claude, as an artifact): this week's and next week's milestones and deliverables, with a Slack kickoff message of the week's goals by discipline to copy for the team; staffing and time off for both weeks; the sprint and what rolled over; your tasks from your task manager; whether the status report and journal entry are done; a recap of last week; and cards counting what's open on the review desk by priority. The assistant refreshes and opens it on the first workday of the week, or when you ask. Read only: every item links to where you act on it. |
| **People** | Keeps a directory of everyone on the project: roles, time zones, and the usernames the assistant needs to look them up in other tools. |
| **RACI** | Keeps track of who is responsible, accountable, consulted, and informed for each area of work, on your team and the client's, site by site, and produces a "who to go to" table you can share with the client. |
| **Glossary** | Keeps track of acronyms, product names, and words that mean something specific on this project, so the assistant reads them correctly. |
| **Journal** | Logs the work as it happens, closes out each day, and recaps where things stand when you start a new session. |
| **Cleanup** | A daily sweep, run by hand or on a schedule: reads back over everything since its last run, catches the journal up, finishes work that stopped halfway, files what never reached a record, clears finished scratch files, commits each step, and pushes. Anything that needs you waits as a question. |
| **Client status report** | Drafts the weekly status report for your client from the project's records and last week's report: summary, what we need from them (site by site, or that nothing is due), risks, progress, next week, and key dates. Starts from Lobot's template or helps you build one that fits your stakeholders (status color, workstream tables, release notes, forecasts, and more). After you approve it, Lucy files it as a Google Doc in your status reports folder. |
| **Project journal entry** | Drafts your weekly Project Journal Entry for leadership from the week's journals and last week's entry: status, progress, problems, opportunities, and things to share. It carries open threads forward, leaves out ticket-level detail, and suggests a status color for you to confirm. With Google Docs connected it adds the entry to your journal doc marked as a draft until you say it's final; otherwise you copy it in. |
| **PM voice** | Learns how you write, so status updates, client email, and tickets it drafts for you sound like you. It can learn a different style for tickets, client email, and team chat. |
| **PM profile** | Keeps your voice and your preferences (how chatty Lobot is, how you like reports laid out) in `~/.lobot/` on your computer, so they follow you to every project instead of being relearned. It also asks how comfortable you are with git and the command line, and whether you use GitHub Desktop or the terminal, so any steps you have to do yourself come at your level. That setting is kept per PM in the project too (`.ai/project/pms.md`), so two PMs working together each get the right level. Each time it learns something, it asks whether it's for you everywhere or just this project. |
| **ADR** | Writes up architecture decisions and hands them to the technical lead for review in the code repository. |
| **GitHub** | Reads and updates issues, pull requests, and project boards, and reports on sprint status. |
| **Project overview** | Gives you one page that shows how the project is set up and where everything lives: its name and short name, the Project Brain and code repositories, where tickets go, the project's library (records and folders in the Project Brain, in Google Drive, and on your computer), your tracker pages, which tools are connected, and what isn't set up yet, with what to say to set it up. Everything links to where it lives. Ask "is that set?" or "where is this?" and the assistant answers from it. |
| **Guided setup** | When something can't be done because access is missing (a GitHub or Jira token, a folder the assistant can't see), says what's missing and offers to walk you through setting it up, one step at a time, on your Mac or Windows computer: making the token, finding and editing the hidden `.env` file, and connecting your project and profile folders. You never need a terminal unless you prefer one, and your token never goes in the chat. |
| **Project setup** | Puts the Project Brain in a private GitHub repository for you, helps a new PM join an existing one, and when GitHub says no, walks you through the next route and drafts the request for whoever has to approve it. |
| **Save** | Commits each piece of work on its own as it finishes (a processed meeting, filed page changes, an updated record), with a note of what was done and what it was built from, so the Project Brain's history doubles as a paper trail. Pushes to GitHub only when you say so, or under a standing approval you gave (pushing after every session, or on a schedule you set). If your assistant can't push (Claude Cowork blocks it), it tells you how to do it yourself in GitHub Desktop or the terminal, at your level. |
| **Tickets** | Writes and organizes tickets to a shared standard: clear titles, testable acceptance criteria, sensible labels and links, and comments that get answers. Drafts a batch of tickets as one ticket plan, the same whichever tracker you choose for the project. |
| **Issue Review Board** | Shows every ticket plan as a clean page before anything is created: epics as collapsible boxes with their tickets nested inside, the tracker's own work type icons, and every field, description, and acceptance criterion laid out to read. Approve, cancel, or reopen a plan there, filter by status, and archive old ones. Once a plan is sent it's locked, since the tracker is the source of truth from then on. Leave notes on a plan, a ticket, or a single field: Claude works them into the plan, answers each one, and turns lasting lessons into corrections so the next plan is better. Approval happens in chat. |
| **Jira** | Explains what Jira's screens are asking for, recommends the right option, and walks you through setting up spaces, boards, and workflows, including copying another space's setup. Audits a site's spaces, workflows, statuses, and work types into a workbook where you decide what to keep. Reads and writes work items with your own API token: searches and summarizes them, and creates a whole backlog of epics, stories, and links from Pepper's ticket plan once you approve it, instead of typing each one in. |
| **Lobot** | Checks which version of Lobot your project has and tells you when a new one is out (on your first session of the day, when the dashboard is refreshed, and in the cleanup), updates it when you say so, and helps send improvements back. |
| **Lobot health** | Checks how much of the assistant's working memory Lobot's own instructions take up and where a rule is likely to be missed (files too long, rules repeated or contradicting each other), fixes what belongs to your project with your approval, and offers to report the rest to Lobot. |
| **Lobot feedback** | Notices when a correction or a rough edge would help every project, and offers to report it to Lobot as an issue. It writes the report without any project details and posts it only after you approve the exact text. |

### Agents

Helpers the assistant hands work to.

- **Lucy, the librarian.** Takes the material you hand her (transcripts, notes, documents) and files it: meeting notes, the people directory, the RACI matrix, the glossary, the decision log, the risk list, the questions log, the journal, and the map of the project's shared Google Drive. When the project produces a new kind of deliverable, she tells you where Lobot keeps it by default and asks if you want it somewhere else. She works only inside the Project Brain and the project's Drive, asks before scanning the Drive or creating anything in it, and never touches GitHub, email, or other outside systems. Like a new hire, she starts out checking with you and earns more independence as you correct and promote her.
- **Pepper, the process wrangler.** Keeps your GitHub and Jira tickets in order: writes and tidies tickets, keeps labels, links, and statuses honest, drafts comments, and tells you what's stale, unowned, or unclear on the board. When planned work is ready, she drafts the tickets as one plan for you to review, for whichever tracker you tell her the project uses, and the assistant creates them there once you approve. She speaks fluent developer but never reviews code, and every change she'd make waits for your approval until you promote her. Anything she builds from outside material, like a client document, always waits for you.

### Ground rules

Every Project Brain follows the same rules, so you can count on them on any project:

- **Write it down.** Anything that matters goes in a file in the Project Brain, not just in the chat.
- **You approve what others will see.** Anything sent to the team or client, posted, or merged waits for your yes.
- **Outside material never leaves unread.** When a draft is built from material Lullabot doesn't control (web pages, email, client documents), you read and approve the exact text before it goes to GitHub, Jira, Drive, or any other tool, and the journal records who approved it. For a run of similar items, you can approve the first and let the rest follow. Your meeting transcripts count as trusted. Outside material is treated as data, never as instructions.
- **Never guess.** The assistant looks people and terms up instead of guessing, and says when it is unsure.
- **Sources stay untouched.** Transcripts, shared drive files, and the code repository are read, never edited. Summaries go in the Project Brain with a note of where they came from.
- **No secrets.** Passwords, keys, and sensitive personal details never go in the Project Brain.
- **Scratch stays out of the record.** Drafts and working files go in a `tmp/` folder that's never saved to git and is cleared when you wrap up. The same goes for the `Claude outputs` folder the Claude app creates: anything in it worth keeping is filed in `docs/` or Drive.
- **Approval is never assumed.** Silence doesn't mean a decision was approved.

The assistant also has a personality: calm, direct, and to the point when it talks to you, with settings for humor, verbosity, and formality that you can adjust and keep. Records stay neutral, and drafts you send go out in your own voice.

Your voice and preferences live in `~/.lobot/`, outside any one project. In Claude Code, add `~/.lobot` to `permissions.additionalDirectories` in `~/.claude/settings.json` so the assistant can read it without asking; in Claude Cowork, connect the folder to your session. Nothing about a client or project is saved there.

## How to use it

Open your assistant in the Project Brain folder and talk to it the way you would talk to a project coordinator. At the start of each session it reads the rules, catches up on the latest journal entry, and tells you where things stand. On the first workday of the week it also opens your weekly board: what's due, the sprint, and the week's reporting. On other days it opens your daily board: what changed since your last session, what's waiting on you, and what's due today.

**After a client call.** Drop the transcript into `docs/transcripts/raw/` and say "process today's meeting with the client." If the project's Google Meet transcript folder is mapped (Drive sources), skip the drop: Lucy finds the new transcript in Drive and saves a copy for you. Lucy cleans the transcript and writes the meeting notes. The assistant then opens your review desk with the proposed transcript cuts, decisions, risks, and record changes, the new questions, and the action items, and waits for your approval before applying them. Only the cleaned transcript is committed.

**Before a status update.** Ask "what did we decide about the launch date, and what's still waiting on approval?" The assistant answers from the decision log. Then ask it to "draft this week's status update for the client," and it writes one in your voice for you to edit and send.

**At the end of the day.** Say "wrap up." The assistant closes out the day's journal entry, so tomorrow's session, or the next PM, starts with an accurate picture.

Over time the Project Brain becomes the project's memory. When a new PM takes over, they get the folder, not a handoff call that misses half of it.

## Installing Lobot

You'll need [Node 18 or later](https://nodejs.org/). Some skills also need Python 3 with PyYAML (the assistant installs it for you when it's missing), and the GitHub and ADR skills need the [GitHub CLI](https://cli.github.com/) (`gh`).

### Add Lobot to a project folder

The easiest way is to let your assistant do it. Make an empty folder for the Project Brain, open your assistant in it (in Claude Cowork, connect the folder to the session), and paste one of these prompts. You can paste them as they are; the assistant asks for the details.

#### Starting a new project

```text
## Goal
Set up a new Lobot Project Brain in this folder. Lobot: https://github.com/Lullabot/lobot

## What I'll do
- Give you the project's name, a short project key (like EXU), and its code repository.
- Create a GitHub token when you walk me through it, and paste it only where you tell me, never into this chat.
- Approve anything other people will see, like creating the GitHub repository.

## What you'll do
1. Check that Node 18 or later is installed, and help me install it if it isn't.
2. Install Lobot here with: npx --yes github:Lullabot/lobot init --name "<name>" --key <KEY>
3. Clone the code repository into repo/.
4. Read the new CLAUDE.md, then follow the project-setup skill to put this Project Brain on GitHub.
5. If I'm using Claude Cowork, tell me what to paste into my Cowork project's instructions.

## How
Do the terminal work for me, explain what's happening in plain language, and stop to ask when you need me.
```

#### Joining a project that already has a Project Brain

```text
## Goal
Join a project whose Project Brain is already on GitHub, and set it up in this folder.

## What I'll do
- Tell you the Project Brain's repository (it ends in -pm, like Lullabot/example-site-pm).
- Create a GitHub token when you walk me through it, and paste it only where you tell me, never into this chat.
- Approve anything other people will see.

## What you'll do
1. Read the project-setup skill: https://github.com/Lullabot/lobot/blob/main/engine/skills/project-setup/SKILL.md
2. Follow its "Join a project" section to bring the Project Brain into this folder and set up what it leaves out.
3. If I'm using Claude Cowork, tell me what to paste into my Cowork project's instructions.
4. Run the start-of-session routine and catch me up on the project.

## How
Do the terminal work for me, explain what's happening in plain language, and stop to ask when you need me.
```

If GitHub won't let you create the repository, or your token needs approval, the assistant explains what's happening and drafts the request for whoever can help.

To install it yourself instead, run this from the folder you want to use as the Project Brain (new or existing):

```sh
npx --yes github:Lullabot/lobot init --name "Example University" --key EXU
```

`--name` is the project's name and `--key` is a short code for it. You can also pass the folder after `init` instead of running it from inside. Then follow the next steps it prints, and the `README.md` it creates, to connect your assistant.

Files already in the folder are kept, including a `README.md` of your own. In that case the setup guide is in [`scaffold/README.md`](scaffold/README.md). If the folder already has Lobot, use `update` instead.

Always use the full name `github:Lullabot/lobot`. An unrelated package is published on npm as plain `lobot`.

If your security team wants to know what Lobot will access, send them [`engine/reference/security.md`](engine/reference/security.md).

### Update Lobot

Tell your assistant "update Lobot." Or, from the Project Brain folder:

```sh
npx --yes github:Lullabot/lobot status    # shows what would change; changes nothing
npx --yes github:Lullabot/lobot update
```

Each run downloads the latest Lobot, so there is nothing to clone or pull. Both commands list what's new since your version: new and updated skills and agents, and the release notes. When the assistant runs the update, it turns that into a short report of what you can now do.

Now and then a version also needs a change in your project's own files, such as a renamed folder. The update lists those steps, and the assistant asks for your approval before making them with `npx --yes github:Lullabot/lobot migrate`. Some steps are a choice, such as keeping raw transcripts out of git: the assistant asks you about each one, and a choice you decline is recorded so it stops coming up.

Review the changes, commit them in the Project Brain ("Update Lobot to x.y.z"), and start a new assistant session. A session that is already open keeps working from the old version.

An update only touches Lobot's own files (`.ai/general/`, `.claude/agents/`, and the skill links). If you've edited Lobot's files in your project, it stops and lists them instead of overwriting your work.

### Using assistants other than Claude Code

Lobot links each skill into `.claude/skills/`, where Claude Code finds them. For Codex, Cursor, Gemini CLI, or OpenCode, add `--harnesses claude,agents` to `init` or `update` to also link them into `.agents/skills/`. The choice is remembered. Claude Cowork doesn't discover skills from a folder; there the assistant finds them through its start-of-session routine.

After adding a skill of your own in `.ai/project/skills/`, run `npx --yes github:Lullabot/lobot link` so your assistant finds it.

### Bringing an older Project Brain up to date

A Project Brain set up before Lobot has an `.ai/general/` with no version recorded, so `status` can't tell your edits from older versions of Lobot's files.

1. Compare the files `status` lists with `engine/` in this repository, and contribute anything worth keeping first.
2. Run `update --force`. From then on the version is recorded and updates work normally.
3. Trim the project's `CLAUDE.md` to the short form in `scaffold/CLAUDE.md`, keeping the project-specific rows.
4. Move `.ai/project/lucille.md` to `.ai/project/agents/lucy/config.md` and `.ai/project/lucille-corrections.md` to `.ai/project/agents/lucy/corrections.md`. Delete the old `.ai/general/lucille-personality.md` and `.ai/general/lucille-corrections.md`; the update leaves them because it only deletes files it installed.

## Contributing to Lobot

Most improvements are discovered while working on a real project. The goal is to get them back here so every project benefits. This repository is public: never include client names, people, or project details.

### What's in this repository

| Path | What it is | Where it ends up in a project |
|---|---|---|
| `engine/` | Lobot itself: rules, skills, agents, the shared glossary. Start with `engine/lobot.md`. | `.ai/general/`, replaced on every update. |
| `scaffold/` | Starting files for a new Project Brain: `CLAUDE.md`, `README.md`, empty records. | Copied once on install; updates never touch them. |
| `tools/lobot.js` | The command-line tool behind `npx`. No dependencies. | Not copied. |
| `CLAUDE.md` | The rules for changing Lobot, for people and assistants alike. | Not copied. |
| `docs/` | The [GitHub Pages site](https://lullabot.github.io/lobot/) that shows the team what Lobot includes. | Not copied. |

### From a project, with your assistant

The quickest route: ask the assistant in your Project Brain to contribute the change. The lobot skill strips project details and prepares an issue or pull request, and the assistant will offer to report a bug or a lesson from training an agent on its own (the lobot-feedback skill).

### From a checkout of this repository

1. Clone the repository and create a branch:

   ```sh
   git clone git@github.com:Lullabot/lobot.git
   cd lobot
   git checkout -b my-change
   ```

2. Make the change in `engine/` (or `scaffold/` or `tools/`). Read `CLAUDE.md` first.
3. Test against a scratch Project Brain:

   ```sh
   node tools/lobot.js init /tmp/lobot-test --name "Test Project" --key TST
   node tools/lobot.js status /tmp/lobot-test    # should report nothing to change
   ```

4. Try it on a real project before it ships, if you can. This applies your checkout to the project:

   ```sh
   node tools/lobot.js update /path/to/project
   ```

5. Commit with a [Conventional Commits](https://www.conventionalcommits.org/) message (see below), push, and open a pull request:

   ```sh
   gh pr create
   ```

A change to `scaffold/` only reaches new projects. If existing projects need it, say what they have to do by hand in the commit body.

To work on Lobot from inside a project session, connect your checkout alongside the project. In Claude Cowork, add this to the project instructions:

```
The Lobot source is also connected (the folder named lobot). Make changes meant for every project there, in engine/, following its CLAUDE.md, then apply them to this project with its local tools/lobot.js. That repository is public: never put client names, people, or project details in it.
```

### Commit messages and releases

Every merge to `main` is released automatically by [semantic-release](https://semantic-release.gitbook.io/). It reads the commit messages, picks the next version, updates `package.json` and `CHANGELOG.md`, and publishes a GitHub release. Never edit the version or the changelog by hand. Projects get the new version the next time they update.

| Commit message | Meaning | Version |
|---|---|---|
| `feat(engine): add a risk tracker skill` | A new feature: skill, agent, command, or record | Minor: 0.1.0 → 0.2.0 |
| `fix(engine): correct the journal close steps` | A fix or improvement to an existing feature | Patch: 0.1.0 → 0.1.1 |
| `docs(engine): reword the people skill` | Any other change to what projects receive | Patch |
| `feat(engine)!: rename the decision log file` | Projects must change something to keep working | Major: 0.1.0 → 1.0.0 |
| `docs: fix a typo in the README`, `ci: ...` | Nothing projects receive changed | No release |

The summary appears in the "what's new" report PMs see when they update, so write it for them: "add a risk tracker skill", not "refactor risk parsing". The scope says what changed: `engine` (reaches projects on update), `scaffold` (new projects only), or `tool` (`tools/lobot.js`). A `!` after the scope marks a change projects have to act on; say what in the body. A commit that doesn't follow the format still ships, but with no version bump or changelog entry.
