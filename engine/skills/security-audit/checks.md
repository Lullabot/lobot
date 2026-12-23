# Where to look for evidence

Part of the security-audit skill (`SKILL.md`). For each topic on the Readiness tab: where the assistant looks, and what each finding supports. Match a row to its topic by its section and wording, not its ID, so a template change doesn't break this. Module and tool names are examples of what to search for; a site may use others.

"Supports In progress" means it shows the work exists. "Supports Verified" means it shows the thing was tested or works, and still needs the PM's confirmation (SKILL.md, "Rules").

## Keep dependencies current

| Topic | Look in | Supports |
|---|---|---|
| Automated updates | `renovate.json` (or `.github/renovate.json5`), `.github/dependabot.yml`, CI steps running `composer audit` or `npm audit`, Drainpipe tasks | In progress: config exists. Verified: its schedule is weekly and recent update pull requests were merged. |
| Advisory watch | `docs/raci.yaml` (the advisories responsibility has an R) | Verified: the R confirms they're subscribed to drupal.org/security and the PSAs. Ask; the code can't show it. |
| Main is deployable | Branch protection, CI on the main branch, the deploy workflow's trigger, ADRs on branching (adr skill) | In progress: CI runs on main. Verified: production deploys from main. |
| Pinned versions | `composer.json` exact pins and `extra.patches`, `package.json`, comments or ADRs explaining a pin | Verified: every pin has a written reason and an owner. |

## Deploy a patch in under one hour

| Topic | Look in | Supports |
|---|---|---|
| Pre-approved deploys | `docs/decisions.yaml`, the SOW (read only), meeting notes, email the PM shares | Verified: a recorded decision or written agreement naming who approves out of hours. |
| Two people can deploy | `docs/raci.yaml` (the deploy responsibility's R names two or more people), the Roster & RACI Sheet's Onboarding tab, the host's access list if the PM shares it | Verified: both have access and their contacts are documented. |
| Smoke tests | A post-deploy CI job (Playwright, Cypress, Behat, or scripted HTTP checks) and its recent runs | In progress: the job exists. Verified: it runs on production deploys and has passed. |
| Rollback | A runbook or README section, the host's backup and restore docs, notes on database updates | Verified: the steps are written down, including database updates or which ones can't be rolled back. |
| Timed drill | Drill & Incident Log | Verified: a drill row under 60 minutes. |

## Emergency controls

| Topic | Look in | Supports |
|---|---|---|
| Login switch | `settings.php` and environment flags, config overrides, a login-blocking module, CDN or WAF rules; the SSO modules in `composer.json` (for example `samlauth`, `openid_connect`, `social_auth`) to list every login path | In progress: a switch exists. Verified: tested with every login path blocked and break-glass access (a Drush one-time login) still working. |
| Read-only mode | `composer.json` and config for a read-only module (for example `readonly_mode`), CDN rules that reject write methods, the site's write paths in the dossier | Verified: tested at both layers, and the write paths are listed. |
| Origin down, serve stale | CDN configuration (Fastly VCL, Cloudflare rules, Akamai properties), `stale-if-error` and grace settings, a cache warmer (for example `warmer`) | Verified: tested on staging with the origin unreachable. |
| Maintenance mode | Runbook steps using Drush, the 503 and `Retry-After` response, the theme's maintenance page template, a static offline page at the CDN | Verified: enabled from the CLI on a test environment and returned 503. |
| Offline pages | The themed maintenance page and the static offline page | Verified: both match the current design. Ask the PM or designer after a redesign. |

## Third-party integrations

| Topic | Look in | Supports |
|---|---|---|
| Inventory | The site's dossier (integrations), `composer.json` and custom modules that call outside services | Verified: every integration is listed with an owner and how to regenerate its keys. |
| Kill switches | Config flags or settings per integration | Verified: each one can be turned off without a deploy. |
| Failure tests | Automated tests with bad keys, timeouts, and error responses; explicit timeouts on HTTP client calls in custom code | In progress: timeouts are set. Verified: each failure case tested. |
| No third-party JS for editors | Tag manager settings (for example role conditions in `google_tag`), theme code that loads scripts | Verified: scripts don't load for logged-in editorial roles. |

## Customer documentation

| Topic | Look in | Supports |
|---|---|---|
| Runbook shared | A runbook mapped in `docs/sources.yaml` or linked from the dossier, and who it was shared with | Verified: shared with the client's named contacts and reachable during an outage. |
| Client access | The client's dashboard and hosting accounts, from the PM or the client | Verified: confirmed with the client for each step. |
| Rehearsal | Meeting notes, the Drill & Incident Log | Verified: walked through with the client on a non-production environment. |
| Contacts and approvers | The runbook, `docs/raci.yaml` | Verified: contacts, commands, and who approves each control are written down. |

## Incident response (optional rows)

| Topic | Look in | Supports |
|---|---|---|
| Communication plan | A plan or templates in Drive, the RACI | Verified: who is told, by whom, and when legal is involved are written down. |
| Evidence and logging | The runbook | Verified: snapshot-first and where actions get logged are agreed. |
| Scoped keys | Hosting, CI, and preview-environment token settings, from the team | Verified: keys reach one project only. |
| Escalation rules | The runbook | Verified: says which control to use for an attack at each layer. |
