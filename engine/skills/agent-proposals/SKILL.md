---
name: agent-proposals
description: Log and settle proposed improvements to the project's agents (docs/agent-proposals.yaml), shown on the dashboard's Agents tab. Use when an agent or the assistant sees a way an agent could do better, when the PM teaches an agent, and when the PM decides a proposal.
---

# Agent proposals

## Why

Agents learn from corrections, but a correction only lands when the PM makes it in the moment. Lobot also notices things on its own: a rule it had to guess at, a kind of item the PM keeps changing, a lesson that would help every project. The proposals log keeps those ideas in one place until the PM decides: apply it to this project, report it to Lobot so every project gets it, or let it go.

## Where

- Record: `docs/agent-proposals.yaml`
- Validator: `validate.py` in this skill's folder (needs PyYAML: "Python and PyYAML" in `.ai/general/lobot.md`)
- Shown on the dashboard's Agents tab (dashboard skill)

## Create the file

A project made before this skill has no `docs/agent-proposals.yaml`. When it's needed (the first proposal, or publishing the dashboard), create it with only this header, then run the validator:

```yaml
# Agent proposals: ways the project's agents could do better, waiting for the PM to apply them here, report them to Lobot, or dismiss them. Ordered by ID (AP-001, AP-002, ...); IDs are never reused.
# Managed by the agent-proposals skill: .ai/general/skills/agent-proposals/SKILL.md
# Validate after every edit: python3 .ai/general/skills/agent-proposals/validate.py docs/agent-proposals.yaml
```

## When to add one

- An agent lists a candidate in its report: a correction it thinks applies to any project, or a rule in a Lobot skill that was missing or unclear.
- The PM leaves `teach` feedback on the dashboard that would help any project (dashboard skill, "Keep it in sync").
- The assistant sees the PM change the same kind of thing an agent produced, twice or more.

Skip one-off slips the PM has already corrected in the moment; those go straight into the corrections log. Adding a proposal is autonomous: it changes nothing until the PM decides.

## Entry format

```yaml
AP-001:
  agent: lucy                  # an agent's name, or "assistant"
  title: "Put product questions on the team's list, not the PM's"
  change: "What would change in the agent's instructions, in one or two sentences."
  why: "What happened that suggests it, in general terms."
  applies_to: general          # project | general (would help any Lullabot project)
  source: "docs/meetings/2026-11-18-sprint-review.md"
  raised: 2026-11-19
  status: proposed             # proposed | applied | reported | dismissed
  decided: 2026-11-20          # when the PM decided; required once it isn't proposed
  issue: "https://github.com/Lullabot/lobot/issues/12"   # when reported
  note: "The PM's note"
```

- IDs are `AP-###`, in order, never reused.
- `title` stays under 100 characters. `change` and `why` are short; no transcripts or quotes.
- A `general` proposal holds nothing about the project: no client, people, or URLs, so it can go to Lobot as it is.

## Deciding

The PM decides on the dashboard's Agents tab or in chat. Never infer a decision from silence.

| Decision | Do |
|---|---|
| Apply to this project | Add the change to the agent's project corrections log (`.ai/project/agents/<name>/corrections.md`) or its `config.md`, as the agent's instructions say. Set `status: applied`. |
| Report to Lobot (`general` proposals only; a `project` one holds project details and can't go to Lobot's public repository) | Draft the issue with the lobot-feedback skill; the PM approves the exact text before it's posted. Set `status: reported` and `issue` to its link. Also apply it to this project if the PM says so. |
| Dismiss | Set `status: dismissed`, with the PM's reason in `note` when they gave one. |

Set `decided` to the date, run the validator, update the dashboard's `agents` document and its `synced`, and mention it in the journal.

## Validate

```sh
python3 .ai/general/skills/agent-proposals/validate.py docs/agent-proposals.yaml
```

Fix every error before moving on.
