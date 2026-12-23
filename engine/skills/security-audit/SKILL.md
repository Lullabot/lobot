---
name: security-audit
description: Set up and work a site's Security Audit Sheet (Lullabot's incident readiness checklist) copied from the PM template, fill it from the code and the records, and turn open items into tickets, emails, risks, and decisions. Use for "set up the security audit", "where are we on security readiness?", or a drill or incident to log.
---

# Security audit

## Why

A critical security release can now land several times a week, sometimes overnight when nobody on the team is working. So every site we maintain should be able to ship a patch to production within an hour, and contain an active exploit before the patch lands, with the client able to switch on the emergency controls themselves. Lullabot's Drupal Incident Response & Prevention Guide sets out what that takes, and its readiness checklist is how a site proves it. The Security Audit Sheet is that checklist for one site: who does each item, where it's tracked, how it was verified, and the gaps with a date to close them. Most of the facts are already in the code and the Project Brain, so the assistant fills in what it can and turns what's left into work.

## Where

| What | Where |
|---|---|
| The template | Lullabot's PM Templates folder in Drive, titled `Security Audit - [template]`. Find it with Drive search by that title; never store its link in Lobot. |
| The site's audit | One Google Sheet per site, copied from the template and mapped in `docs/sources.yaml` as `security-audit` (`security-audit@<scope>` per site when the project has scopes): `purpose: deliverable`, `filed_by: security-audit`, `edit: ask`. The Sheet is the only record; nothing is copied into `docs/`. |
| Who does each item | `docs/raci.yaml` (raci skill). The Sheet names RACI responsibilities, never people. |
| Where to look for evidence | `checks.md` in this skill's folder |

The Sheet has three tabs: **How to Use** (setup fields, a live summary, the RACI responsibilities, the column guide), **Readiness** (the checklist), and **Drill & Incident Log**. Item rows on Readiness have an ID starting `SEC-`; rows without one are section headings. Find columns by their header text, never by letter: PMs restyle and add columns.

## Rules

- **Edit level `ask`.** Every change to the Sheet is proposed with its exact values and made only after the PM approves (drive-sources skill, "Edit levels"). Read the rows you'll change right before writing, and never overwrite a cell someone changed since your last read without asking.
- **People live in the RACI.** Never type a name into the Sheet. Each row's RACI Responsibility points to a row in `docs/raci.yaml`; resolve R and A there when you need a person.
- **IDs are stable.** Never renumber or reuse one. A new item goes at the end of its section's group with the next unused number.
- **Verified means a person checked it.** The assistant proposes Verified only with evidence that the thing was tested or exists (a passing job, a drill time, a document), names that evidence in the Evidence column, and the PM confirms. Finding a config file is evidence for In progress, not Verified. Gap accepted needs a decision (decision-log skill). Not applicable needs a reason in Notes.
- **No secrets.** Never write credentials, tokens, origin addresses, break-glass links, or the commands that carry them into the Sheet, a ticket, or an email. Point to where they're kept.
- **Read only on infrastructure.** The assistant reads code, config, and documents to gather evidence. It never deploys, runs anything against a server, or switches a control on or off.
- **Internal until the PM says otherwise.** The audit lists a site's security gaps. Map it `shared_with_client: false` and keep it in a folder the client can't open unless the PM chooses to share it.
- **The checklist is the template's.** A change every site would want goes in the template (ask the PM; it isn't Lobot's file), then is offered to existing copies. A change for one site is made in its copy.

## Set up a site's audit

Run once per site, the first time the PM asks for the security audit or a readiness check.

1. **Already mapped?** If `docs/sources.yaml` has `security-audit` (or the site's `security-audit@<scope>`), open it and skip to "Audit pass".
2. **Find the template** with Drive search for the exact title. If none or several match, ask the PM for the link.
3. **Where it lives.** Hand this to Lucy (drive-sources skill, "Where a deliverable lives"). Lobot's default is the Project Management folder of the project's shared drive, or a Lullabot-only folder when the client can see that drive. Say why: it lists the site's security gaps.
4. **Copy it** there with the Drive connector, named `<KEY> Security Audit`, or `<KEY> <Site> Security Audit` per site. This is a change in Drive, so it follows Lucy's autonomy for Drive changes: name exactly what will be created and where, and wait for the PM's yes at junior.
5. **Map it** in `docs/sources.yaml` (kind `file`, purpose `deliverable`, `filed_by: security-audit`, `edit: ask`, `shared_with_client: false`) and run the drive-sources validator.
6. **Fill in Setup** on How to Use: the project and site names, and the RACI matrix link (the `raci` source's link in `docs/sources.yaml`, when there is one). Propose the values; write them once approved.
7. **Connect the RACI.** Read the responsibilities listed on How to Use (the Sheet's list, not a copy in this skill). For each one `docs/raci.yaml` doesn't already cover, propose a row through the raci skill, in the area the Sheet suggests, asking the PM who is R and A on each side. Client-accountable rows need a backup and a response window, as the raci skill says. Adding rows to an agreed matrix doesn't need a new agreement; changing who is A on an existing row does.
8. **Journal** the setup with the Sheet's link, then offer the first audit pass.

## Audit pass

For "fill in the security audit", "where are we on security?", or after a change that touches an item (a new integration, a new CDN, a drill).

1. **Read** the Readiness tab whole (`get_values` on its open range) and the How to Use summary.
2. **Gather evidence** for each open row from the sources in `checks.md`: the code repository (local checkout or the github skill, read only), the site's dossier (hosting, CDN, integrations), the decision log, the RACI, meeting notes, and mapped Drive documents. Note the source of each finding.
3. **Propose changes** only where the evidence supports them: Party, Status, Evidence, Notes, Target Date, Next Review. Show one table in chat (ID, item, field, current, proposed, source), grouped by section, and list after it the rows you couldn't judge and the question that would settle each one.
4. **Write** the rows the PM approves, read them back, and check them against the column rules on How to Use.
5. **File what it raises,** each through its skill, citing the row's ID and the Sheet's link: a Critical or High row that is Blocked or past its Target Date is a risk candidate (risks skill); Gap accepted is a decision, approved by the A of the row's responsibility (decision-log skill); something only the client or a vendor can answer is a question (questions skill).
6. **Journal** what changed, with the counts from How to Use.

## Turn open rows into work

When the PM picks rows to act on ("make tickets for the emergency controls", "email the host about the origin switch"):

- **Tickets** (Tracked In is Jira or GitHub): draft a ticket plan through the tickets skill. One ticket per row unless the PM groups them; the title starts with the row's ID; the description says what has to be true, why (the guide's section), and the evidence that will verify it (`checks.md`). Once the tickets exist, propose Tracked In and Tracking Link for each row.
- **Emails** to the client, host, or another vendor: draft in the PM's voice (pm-voice skill), addressed to the R and A of the row's responsibility. Anything drawn from a client or vendor source gets the full review in `.ai/general/human-review.md`. The assistant never sends.
- **The PM's own follow-ups** go to the task list (tasks skill), naming the row's ID.
- **Work kept in the Sheet** (Tracked In is This sheet) gets its next step in Notes & Follow-ups.

## Drills and incidents

When the PM reports a timed drill, a control test, or an incident, propose a row on Drill & Incident Log (date, type, summary, controls used, minutes from release to production, follow-ups, who logged it, as a RACI role or "PM"). A drill under an hour is evidence for the drill row on Readiness: propose Verified On, Evidence, and a Next Review six months out. An incident also gets a journal entry, and its follow-ups go through "Turn open rows into work".

## Reporting

For "how's security readiness?", read How to Use and Readiness and answer in chat: the status counts, Critical and High items not verified, Target Dates passed, and reviews due, each open item with its ID and RACI responsibility. Nothing leaves the Project Brain without the PM's approval.
