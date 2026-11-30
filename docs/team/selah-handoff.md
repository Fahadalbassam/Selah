# Selah hand-off

Written 30 November 2026 from `origin/main` at `eb6e6f8` (PR #254, 24 November 2026; migrations end at 0115).

For the six-student team, this semester and next, and for anyone who takes the project over. It tells you where every file is, how to run Selah, what each feature does, what is tested, and what is still open.

This document is internal. It says what is built and tested. The course report (Chapters 1 to 4) describes the same system as a plan; do not copy "built" statements from here into those chapters.

**Three rules before anything else.**

1. Sample data only. No real client file has ever been in Selah. The sample firm is the fictional Mizan Advisory.
2. Never write the partner consulting firm's name, a real client name or a key into code, tests, logs, commit messages or repository documents.
3. Never read or print a `.env` file outside your own copy. They hold secrets (section 3.6).

Contents: 1 Summary · 2 Where everything is · 3 How to run it · 4 Repository map · 5 Every feature · 6 Roles and permissions · 7 Security, privacy and AI safeguards · 8 Testing and quality · 9 History · 10 What is open · 11 Next steps

---

## 1. One-page summary

**What Selah is.** Selah (صلة) is a web platform for a consulting firm and its clients. It follows each consulting recommendation through to implementation: finding, recommendation, owner and deadline, actions, evidence, the consultant's review, sign-off and follow-up. It is Arabic first, with English on the same screens. It has an assistant that answers only from material the asking person is allowed to see, with citations.

**Who uses it.** Firm side: firm admin, lead consultant, deputy, consultant, observer. Client side: client admin, client manager (who may be named sponsor or coordinator on a project), action owner. Some clients have no accounts at all ("firm-run").

**Where everything lives.**

| Thing | Place |
|---|---|
| Code and documents | GitHub `Fahadalbassam/Selah` (private), branch `main` |
| The owner's main copy (the walkthrough runs from here) | `C:\Projects\selah-fresh` |
| A clean copy of `main` | `C:\Projects\selah-lead` |
| The course report (Word) | `C:\Users\fbass\Downloads\CS 511 Project Final Report Template (draft) Nov24(2).docx`, and the same file in the repository as `report/CS511-final-report-draft.docx` |
| The bundle sent to the team on 25 November | `C:\Users\fbass\Downloads\Selah-files-2026-11-25.zip` |
| Scenario screenshots (not in the repository) | `C:\Projects\selah-scenario-shots\` |
| The study guide (private page) | https://claude.ai/artifact/BtP6gXZnaopEabsLaZtdjj |
| The feature map (open in a browser, works offline) | `docs/selah-map.html` |

**State today.**

| Question | Answer |
|---|---|
| Is it built? | Yes. 29 features and 8 sub-features are on `main` (231 merged pull requests, 20 October to 24 November 2026). |
| On what data? | Sample data only: a fictional firm and four fictional clients. |
| Is it used with real clients? | No. It is not deployed. The server is not running Selah. |
| Is it tested? | Yes, on one laptop. Latest full run 22 November: 1,188 unit tests (1 fails because it reads a setting of the machine), 1,492 database tests, 6 upload-scanning tests, 181 AI service tests. End-to-end on 19 to 20 November: 67 passed, 1 failed, 3 not run. 34 written scenarios; scenario 19 (the isolation sweep) is not finished. |
| Is it ready for production? | No. This is not claimed anywhere. See section 10. |
| The report | Chapters 1 to 4 were submitted as the plan (96 pages, Nov24 version). Chapters 5 and 6 are still the template text. Chapter 5 (implementation and testing) is next semester's work. |
| The most urgent open item | G05: a new version of a file keeps the assistant switch without a new consent. It is a real privacy bypass and it is not fixed. |

**Read these first, in this order:** `CLAUDE.md` (one page of rules for anyone changing the code), `docs/handoff.md` (how it is built), `docs/system-map.md` (every feature and its files), `docs/team/src/01-selah-handbook.md` (what Selah does, for the team), `docs/team/gaps-and-priorities.md` (what is wrong), `docs/review/final-status.md` (what was measured).

---

## 2. Where everything is

Repository paths are relative to the repository root. They exist on `origin/main` and in `C:\Projects\selah-lead`.

**Warning about `C:\Projects\selah-fresh`.** On 30 November its local `main` was at `37048ad` (PR #146, 4 November), 126 commits behind `origin/main`. Most files listed below (the system map, the team documents, the scenarios, the report) are **not in that folder until you run `git pull`**. `C:\Projects\selah-lead` is a git worktree of the same repository, checked out at the tip of `origin/main` (detached HEAD), so read the files there, or on GitHub.

### 2.1 Report and course

| What it is | Path | Who it is for |
|---|---|---|
| The report, Nov24 version with Chapter 4 (96 pages) | `C:\Users\fbass\Downloads\CS 511 Project Final Report Template (draft) Nov24(2).docx`; identical copy in the repository: `report/CS511-final-report-draft.docx` | The team, the supervisor |
| Backup of the report before Chapter 4 was written | `C:\Users\fbass\Downloads\CS 511 Project Final Report Template (draft) Nov24(2) - before Chapter 4.docx` | The team (to compare) |
| Every change made to the report, the open notes, and the Chapter 5 plan | `report/changes.md` | The team |
| The report's figures (10 diagrams for Chapter 4, 8 screenshots) | `report/figures/` (`fig-4-01-process.png` to `fig-4-10-target-by-area.png`, `shot-01-...` to `shot-08-...`) | Whoever edits the report |
| The report as PDF | Inside the zip: `CS511-final-report-Nov24-with-Chapter4.pdf` | Readers without Word |
| The change list as PDF | Inside the zip: `Selah-report-changes.pdf`. An older copy (24 Nov, 21:47) is at `C:\Users\fbass\Downloads\Selah-report-changes.pdf`; the zip's copy is newer | The team |
| The course template | `C:\Users\fbass\Downloads\CS 511 Project Final Report Template.pdf` | Whoever writes Chapters 5 and 6 |
| The partner firm's two briefing decks | `C:\Users\fbass\Downloads\Maayish_Kickoff_Session.pdf`, `C:\Users\fbass\Downloads\Maayish_DeepDive_Session.pdf` | The team. Background only, not requirements (see `docs/future/selah-target.md` section 7). Keep them out of the repository |
| Older report drafts | `C:\Users\fbass\Downloads\CS 511 Project Final Report Template (draft).docx`, `... (draft) (1).docx`, `... (draft).pdf` | History only |
| The study guide for the presentation (questions and answers by chapter) | Private page: https://claude.ai/artifact/BtP6gXZnaopEabsLaZtdjj. Source, builder and PDF in `docs/team/study-guide/` (selah-study-guide.md, build_guide.py, Selah-study-guide.pdf) | The six students |

### 2.2 Team documents

| What it is | Path | Who it is for |
|---|---|---|
| Handbook for the team: what Selah is, words, roles, every screen, design rules, what is planned | `docs/team/src/01-selah-handbook.md`; PDF `docs/team/01-selah-handbook.pdf` | Every team member, first read |
| Workflows: 16 flows, what the scenarios found, the first batch of fixes | `docs/team/src/02-selah-workflows.md`; PDF `docs/team/02-selah-workflows.pdf` | The team; whoever fixes the gaps |
| Production path: what is solid, what is only built, the go-live lists | `docs/team/src/03-selah-production-path.md`; PDF `docs/team/03-selah-production-path.pdf` | Whoever deploys; the firm's IT person |
| How the three PDFs are made | `docs/team/src/build.py`, `docs/team/src/style.css`, and the `.html` files beside them | Whoever updates the PDFs |
| Testing guide: each suite, how to run it, counts, flaky tests | `docs/team/testing-guide.md` | Whoever runs tests or writes Chapter 5 |
| Gaps and priorities: coverage by scenario, 70 gaps G01 to G70, the first batch | `docs/team/gaps-and-priorities.md` | Whoever fixes things next |
| The target product: 85 features (32 built, 36 to refine, 17 planned), 20 "bumps", 34 open questions | `docs/future/selah-target.md` | The team and the firm |
| The target product as an interactive map | `docs/future/selah-target-map.html` | Same |
| The system map: every feature with its pages, routes, services, tables, tests and links | `docs/system-map.md` | Developers |
| The Selah map (interactive, built from the system map: 37 nodes, 70 links) | `docs/selah-map.html`; generator `scripts/selah-map/build.mjs` | Developers |
| Hand-off for new team members (older, 4 Nov; still right on stack and decisions) | `docs/handoff.md` | New developers |
| Rules for anyone changing the code | `CLAUDE.md` | Developers |
| Project front page | `README.md` | Everyone |
| The handbook for the firm and its clients, Arabic and English | `docs/handbook/ar.md`, `docs/handbook/en.md` (index); `docs/handbook/firm/`, `docs/handbook/client/`, `docs/handbook/limits/`, `docs/handbook/technical/`, `docs/handbook/later/` (each has `ar.md` and `en.md`) | Firm staff, client people, the firm's IT person |
| The team walkthrough: accounts, cases, tour, isolation checks, demo questions | `docs/walkthrough.md` | Anyone trying the app |
| The master checklist of items, with PR numbers | `docs/progress-checklist.md` | The team |
| The assistant value test and its score sheet (not run yet) | `docs/value-test.md`, `docs/value-test-score-sheet.csv` | The owner; next semester's testers |
| Reference documents, one topic each | `docs/authorization.md`, `docs/rules.md`, `docs/security.md`, `docs/data-architecture.md`, `docs/data-model.md`, `docs/accounts.md`, `docs/assessments.md`, `docs/engagement.md`, `docs/firm-settings.md`, `docs/import-export.md`, `docs/indicator-data.md`, `docs/intake.md`, `docs/meetings.md`, `docs/metrics.md`, `docs/placement.md`, `docs/tooltips.md`, `docs/translations.md`, `docs/ui-guidelines.md` | Developers |
| The assistant: design, masking, number scanner, jobs, evaluation | `docs/assistant.md`, `docs/assistant-eval-results.md` | Developers; Chapter 5 writers |
| Operations: way in, backups, restore, upgrades, **Before go-live**, breach runbook | `docs/operations.md` | The operator |

### 2.3 Review records

| What it is | Path | Who it is for |
|---|---|---|
| Final status of the review run (22 Nov): what was done, scenarios 1 to 21, test counts, measurements, what is not done, caveats, how to run | `docs/review/final-status.md` | Everyone; the source for Chapter 5 formats |
| The lead's log, day by day (16 to 22 Nov): gates, decisions, mistakes | `docs/review/lead-log.md` | Whoever needs the "why" |
| Scenario reports 1 to 34 (46 files; some scenarios have an English twin) | `docs/review/scenarios/` (`01-new-client-to-plan.md` to `34-upload-link-join-request-access-review.md`) | Testers |
| Address lists for the isolation sweep | `docs/review/scenarios/urls-A.json`, `urls-b.json` (partial), `urls-C.json`, `urls-D.json` | Whoever runs scenario 19 |
| Step log of scenario 20 | `docs/review/scenarios/work-log.jsonl` | Reference |
| Files used in the scenarios (Word, Excel, PDF, an injection text, an Arabic charter) | `docs/review/scenario-files/` (see its `README.md`) | Testers |
| The scenario plan (titles and steps for 1 to 21) | `docs/review/work/scenarios-plan.md`, `docs/review/work/scenario-brief.md` | Testers |
| The page audit for Gate A (778 screens per language, 14 accounts) | `docs/review/page-audit.md`; per-role audits `docs/review/work/audit-firm-admin.md`, `audit-consultants.md`, `audit-client-admin-manager.md`, `audit-action-owners.md`, `audit-public.md`, `audit-review.md`, `audit-brief.md` | Designers, reviewers |
| Gate decisions | `docs/review/decisions/2026-11-17-gate-a-followups.md`, `docs/review/decisions/2026-11-17-org-chart-and-visibility-recommendation.md`, `docs/review/agenda-options.md`, `docs/review/unfinished-assessment.md` (Gate B) | Whoever asks "who decided this" |
| Independent reviews of each change (about 60 files) | `docs/review/work/` (for example `privacy-leaks-review.md`, `leak-fixes-review.md`, `audience-picker-review.md`, `org-chart-*-review.md`, `report-flow-review.md`, `phase3-classification.md`, `phase3-assistant-redaction.md`) | Reviewers |
| The end-to-end run on the production-like stack | `docs/review/work/e2e-stack-run.md` | Whoever runs it again |
| Dependabot triage | `docs/review/work/dependabot-triage.md` | Whoever handles updates |
| The assistant's model, retrieval and redaction design (section 7) | `docs/review/section-7-model-retrieval-redaction.md`; PDF `docs/review/inputs/section-7-local-model-retrieval-redaction.pdf` | AI work |
| Inputs to the review: plans, research, earlier PDFs | `docs/review/inputs/` (`plan/`, `research/`, `selah-big-prompt.md`, `selah-big-prompt-v2.md`) | History |
| Review screenshots kept in the repository (39 folders) | `docs/review/shots/` | Reviewers |
| The bug tracker from the two-sided review | `docs/testing/bug-tracker.md` | Developers |

### 2.4 Code

| What it is | Path | Who it is for |
|---|---|---|
| The web app (both portals and the API) | `apps/web/` | Developers |
| Pages | `apps/web/src/app/(app)/` (signed in), `apps/web/src/app/(auth)/` (sign-in), `apps/web/src/app/(public)/` (signed out) | Front-end |
| API routes (266 `route.ts` files), all built with `route()` | `apps/web/src/app/api/`; `apps/web/src/server/http.ts` | Back-end |
| Services (75 files; every function calls `authorize()` first) | `apps/web/src/services/` | Back-end |
| The permission check | `apps/web/src/authz/authorize.ts`, `apps/web/src/authz/policy.ts`, `apps/web/src/authz/types.ts`, `apps/web/src/authz/workflow.ts`, `apps/web/src/authz/retrieval.ts` | Anyone changing who sees what |
| Database tables (Drizzle) | `apps/web/src/db/schema/` (`app.ts`, `auth.ts`, `org-chart.ts`, `org-chart-plans.ts`) | Back-end |
| Database rules: SQL migrations (103 files, `0000_baseline.sql` to `0115_org_chart_copy_ids.sql`) | `apps/web/drizzle/`; the journal `apps/web/drizzle/meta/_journal.json` | Back-end |
| Sign-in and sessions (Better Auth) | `apps/web/src/auth/` | Back-end |
| Background jobs | `apps/web/src/jobs/` (logic), `apps/web/scripts/` (runners, `jobs.sh`) | Back-end, operator |
| Shared components and the UI kit | `apps/web/src/components/`, `apps/web/src/components/ui/` | Front-end |
| Arabic and English words | `apps/web/messages/ar.json`, `apps/web/messages/en.json` | Anyone changing a label |
| Sample data: plain seed and the walkthrough seed | `apps/web/scripts/seed.ts`, `apps/web/scripts/walkthrough/seed.ts`, `apps/web/scripts/walkthrough/files.ts` | Developers, testers |
| The AI service (Python, FastAPI) | `services/ai/app/main.py`, `llm.py`, `prompt.py`, `config.py` | AI work |
| The local launcher | `scripts/local.mjs`; root `package.json` | Everyone |
| Database roles created on first start | `db/init/01-roles.sh` | Operator |

### 2.5 Tests

| What it is | Path | Who it is for |
|---|---|---|
| Unit tests (78 files) | `apps/web/tests/*.test.ts`; config `apps/web/vitest.config.ts` | Developers |
| Database tests, row-level security (100 files) | `apps/web/tests/db/*.test.ts`; config `apps/web/vitest.db.config.ts` | Developers |
| Upload scanning test (real ClamAV) | `apps/web/tests/scan/scan.test.ts`; config `apps/web/vitest.scan.config.ts` | Developers |
| AI service tests | `services/ai/tests/test_service.py`, `services/ai/tests/test_stream_hangup.py` | AI work |
| End-to-end tests (13 spec files, Playwright with axe) | `apps/web/e2e/` (read `apps/web/e2e/README.md`); config `apps/web/playwright.config.ts`; stack `docker-compose.test.yml` | Testers |
| The assistant's evaluation scripts and the labelled test set (164 files, 118 questions) | `apps/web/scripts/assistant-eval/` (`testset-seed.ts`, `testset-run.ts`, `run.ts`, `client-run.ts`, `testset/`) | AI work, Chapter 5 |
| Screen-capture scripts used by the page audit | `apps/web/scripts/review/` | Reviewers |
| CI (four jobs: web, database, scan, ai) | `.github/workflows/ci.yml` | Everyone |
| The dated exception list for the security check | `apps/web/audit-allowlist.json`, `apps/web/scripts/npm-audit.mjs` | Developers |

### 2.6 Operations

| What it is | Path | Who it is for |
|---|---|---|
| The full stack in Docker (database, storage, scanner, PDF, model, AI, web, mail, jobs, edge) | `docker-compose.yml` | Operator |
| A second copy on one machine | `docker-compose.instance.yml` | Developers |
| The production-like test stack | `docker-compose.test.yml` | Testers |
| Backup, restore, restore drill, readiness, upgrade | `ops/backup.sh`, `ops/restore.sh`, `ops/restore-drill.sh`, `ops/readiness.sh`, `ops/upgrade.sh`, `ops/lib.sh` | Operator |
| The web server in front (Caddy; direct or tunnel) | `ops/edge/Caddyfile` | Operator |
| The one-time clean-up before go-live (written, not run) | `apps/web/scripts/pre-go-live/clean-private-names.ts` | Operator |
| Dependency update settings | `.github/dependabot.yml` | Developers |
| The technical pack for the firm's IT person | `docs/handbook/technical/en.md`, `docs/handbook/technical/ar.md` | The firm's IT person |

### 2.7 Assets

| What it is | Path | Who it is for |
|---|---|---|
| Brand marks used by the app | `apps/web/public/brand/` (`mark.png`, `wordmark-dark.png`, `wordmark-light.png`) | Front-end |
| Logo studies | `C:\Users\fbass\Downloads\Selah Logo Variations Grid.png`, `C:\Users\fbass\Downloads\Selah_Expanded_Sidebar_Wordmarks\` | Designers |
| Scenario screenshots, one folder per scenario | `C:\Projects\selah-scenario-shots\` (folders `01` to `34`, some with `en` or `d` twins; early ones are named `3`, `4`, `5`, `6`, `7`; browser scripts in `_tools\`). Not in the repository and not backed up | Testers; Chapter 5 evidence |
| Report figures | `report/figures/` | Report editors |
| The first vision and scope notes | `C:\Users\fbass\Downloads\Selah_Claude_Context_Pack\` (files `00` to `04`) | History |

### 2.8 The temporary folder (may be cleared)

`C:\Users\fbass\AppData\Local\Temp\claude\6bb85cd5cd69e2b5\b073aec9-64a2-471f-bb31-96bd97c7bfab\scratchpad\out\` is a temporary folder. A restart or a clean-up can empty it. Copy anything you need.

| File there | Durable copy? |
|---|---|
| `CS511-final-report-Nov24-with-Chapter4.pdf` | Yes: inside `C:\Users\fbass\Downloads\Selah-files-2026-11-25.zip`. The Word source is in the repository (`report/CS511-final-report-draft.docx`) |
| `Selah-report-changes.pdf` | Yes: inside the zip. The source is `report/changes.md` |
| `Selah-report-changes.html` | No copy of the page itself; it can be made again from `report/changes.md` |
| `Selah-study-guide.html` | The page is published at https://claude.ai/artifact/BtP6gXZnaopEabsLaZtdjj and can be rebuilt with `docs/team/study-guide/build_guide.py` |
| `selah-study-guide.md` (the source text), `build_guide.py` (makes the page and PDF), `Selah-study-guide.pdf` | Yes: `docs/team/study-guide/` in the repository |
| `recommendations.md` (recommendations by chapter for the report, 24 Nov) | Yes: `report/recommendations.md` in the repository |
| `CS511-final-report-draft.pdf` (an earlier PDF, 24 Nov 13:18) | No. Superseded by the Nov24 PDF above |
| `selah-handoff.md` (this document) | Yes: `docs/team/selah-handoff.md` in the repository |
| `word\`, `_rels\`, `docProps\`, `customXml\`, `docMetadata\`, `[Content_Types].xml` | Not needed: an unpacked copy of the Word file |

The zip `C:\Users\fbass\Downloads\Selah-files-2026-11-25.zip` holds eight files: the report (`.docx` and PDF), the change list PDF, the three team PDFs, `selah-map.html` and `selah-target-map.html`. The last five are the same sizes as the files in the repository.

Older copies in Downloads to ignore: `01-selah-handbook.pdf`, `02-selah-workflows.pdf`, `03-selah-production-path.pdf` (7 to 16 November; the repository's PDFs of 24 November are newer), `selahHandbook.pdf`, `Selah Workflows.html`, `Selah Production Path.html`, `selah-handoff.md` (4 November; the same text as the older `docs/handoff.md`).

---

## 3. How to run it

### 3.1 What you need

- Windows, macOS or Linux with **Docker Desktop running**.
- **Node.js 22.12 or newer**.
- Git. On Windows clone with Git for Windows.
- For the assistant: about 4 GB of free disk for the two models (the first start downloads them) and 16 GB of memory given to Docker is what the test laptop used.
- For the virus scanner (ClamAV): at least 3 GiB of free memory.

### 3.2 Commands

Run them from the repository folder.

| Task | Command |
|---|---|
| Start the walkthrough with clean data (first time, or to reset) | `npm run walkthrough -- --fresh` |
| Start the walkthrough again and keep your changes | `npm run walkthrough` |
| Walkthrough without the assistant | `npm run walkthrough -- --no-ai` |
| Skip the page warm-up | `npm run walkthrough -- --no-warm` |
| Plain sample data, lean (no scanner, no assistant, two-step off) | `npm run dev:local` |
| The same with the virus scanner and the local model | `npm run dev:local -- --full` |
| Stop the containers and keep the data | `npm run stop:local` |
| Stop and **delete** the local sample data | `npm run reset:local` |
| Every test suite, end-to-end included (about 30 minutes or more) | `npm run test:all` |
| Every suite except end-to-end | `npm run test:all -- --quick` |
| Rebuild the Selah map (also checks every path in the system map exists) | `npm run map` |

The script behind all of them is `scripts/local.mjs`. The steps by hand are in `README.md`.

**A second copy beside the first (`SELAH_INSTANCE`).** Run the same commands from another clone or worktree with `SELAH_INSTANCE=<short name>` set (letters and digits). The copy gets its own containers, database, files and ports. Every port moves up by `SELAH_PORT_OFFSET` (10 unless you set it, in tens). Keep the variable set for every command in that copy. In PowerShell: `$env:SELAH_INSTANCE="lead"; npm run dev:local`. In a named copy `test:all` skips the end-to-end suite on purpose.

### 3.3 Accounts

All walkthrough accounts use the published test password **`123456789@Pass`** (localhost only; set `WALKTHROUGH_PASSWORD` before a `--fresh` load to change it). The plain seed (`dev:local`) uses other addresses (`sara@mizan.example` and so on, listed in `README.md`) with the password from `SEED_PASSWORD`.

| Email | Person | Role |
|---|---|---|
| admin@mizan.test | Sara Al-Otaibi | Firm admin |
| lead@mizan.test | Khalid Al-Shamri | Lead consultant, Al-Nukhba |
| deputy@mizan.test | Noura Al-Qahtani | Deputy lead, Al-Nukhba; leads the firm-run subsidiary |
| consultant@mizan.test | Omar Al-Zahrani | Consultant on the board project |
| observer@mizan.test | Layla Al-Harbi | Observer on the board project |
| lead2@mizan.test | Majed Al-Subaie | Lead of Rawdah and Al-Waha |
| admin@nukhba.test | Fahd Al-Dosari | Client admin, Al-Nukhba |
| sponsor@nukhba.test | Mansour Al-Anzi | Client manager and sponsor, Al-Nukhba |
| manager@nukhba.test | Reem Al-Harbi | Client manager and coordinator, Al-Nukhba |
| owner@nukhba.test | Abdullah Al-Mutairi | Action owner (legal), Al-Nukhba |
| finance@nukhba.test | Salma Al-Shehri | Action owner (finance), Al-Nukhba |
| admin@rawdah.test | Hind Al-Zahrani | Client admin and sponsor, Rawdah |
| manager@rawdah.test | Yousef Al-Ghamdi | Client manager, Rawdah |
| owner@rawdah.test | Dana Al-Omari | Action owner, Rawdah (never signed in) |

The firm is the fictional Mizan Advisory. The clients are Al-Nukhba Holding, Rawdah Foundation, and two with no accounts: Al-Waha Family Office and Al-Nukhba Real Estate Development. All of this is in `docs/walkthrough.md`.

### 3.4 Ports

| Service | First copy | A named copy (default offset 10) |
|---|---|---|
| App | 3000 | 3010 |
| Mail inbox (Mailpit) | 8025 | 8035 |
| SMTP | 1025 | 1035 |
| Database (Postgres) | 5432 | 5442 |
| File storage | 9000 | 9010 |
| Virus scanner | 3310 | 3320 |
| Local model (Ollama) | 11434 | 11444 |
| AI service | 8000 | 8010 |
| PDF renderer | 3001 | 3011 |

Copies used so far: `lead` (offset 10, app 3010), `scena` (40, app 3040), `scenb` (50, 3050), `scenc` (60, 3060), `scend` (70, 3070). The scenario copies' worktrees are under `C:\Projects\selah-fresh\.claude\worktrees\` (`scen-a` to `scen-d`); their data volumes were kept when work paused.

### 3.5 Warnings

- **`--fresh` wipes data.** It deletes that copy's local database and stored files and loads the walkthrough again. Downloaded models are kept. Without `SELAH_INSTANCE` it acts on the first copy.
- **`reset:local` also deletes** the local sample data.
- Never run `--fresh` while someone else uses the same database server. It deleted other people's test databases once.
- Dates in the sample data are relative to the day it was loaded. Load with `--fresh` on the day of a demo or a test.
- The app runs in development mode. Each page compiles the first time it is opened, so first visits are slow. These times say nothing about production.
- On a `--full` copy, seeded files cannot be downloaded: their scan status is "skipped".
- The lean start (`dev:local` without `--full`) keeps uploads unscanned and has no assistant.
- Never share one test database between two people or two runs.
- The first copy in `C:\Projects\selah-fresh` is behind `main` (section 2). After `git pull` it will need the new migrations; the simplest path is `npm run walkthrough -- --fresh`.

### 3.6 The `.env` files

They exist, are git-ignored and hold secrets. Do not open them in a shared screen, paste them, or commit them.

| File | What it is for |
|---|---|
| `.env` (repository root) | Passwords and secrets for the Docker services; written with random values on the first `dev:local` run |
| `apps/web/.env.local` | The web app's settings for this copy (addresses, ports, the copy's name) |
| `.env.example`, `apps/web/.env.example` | Templates with no secrets; safe to read |
| `apps/web/.env.mailcheck` (in `selah-fresh` only) | Settings for the mail relay check |

A hosted-model key was once printed in a log during the review. The owner was advised to rotate it. Confirm that this is done (section 10.9).

---

## 4. Repository map

| Folder | One line |
|---|---|
| `apps/web/` | The Next.js app: both portals and the API, in TypeScript |
| `apps/web/src/app/` | Pages: `(app)` signed in, `(auth)` sign-in, `(public)` signed out; `api/` holds the routes |
| `apps/web/src/authz/` | The one permission check. Pure functions, fully unit-tested |
| `apps/web/src/server/` | `http.ts` with `route()`, the only way to write an API route; errors; page helpers |
| `apps/web/src/services/` | Business logic. Every function calls `authorize()` first |
| `apps/web/src/db/` | The database client and the Drizzle schema |
| `apps/web/src/auth/` | Better Auth: sign-in, sessions, two-step, links |
| `apps/web/src/jobs/` | Background job logic (mail, reminders, indexing, health, metrics, AI jobs) |
| `apps/web/src/components/`, `src/lib/`, `src/hooks/`, `src/i18n/` | Screens' building blocks, shared helpers, language setup |
| `apps/web/messages/` | Every label in Arabic and English |
| `apps/web/drizzle/` | SQL migrations, applied in order. `0000_baseline.sql` is the starting schema; the latest is `0115_org_chart_copy_ids.sql`; the next free number is 0116 |
| `apps/web/scripts/` | Job runners, seeds, the walkthrough data, evaluation scripts, the pre-go-live script |
| `apps/web/tests/`, `apps/web/e2e/` | Unit, database and scanning tests; end-to-end tests |
| `services/ai/` | The Python AI service: embeddings, cited answers, summaries, behind one provider interface |
| `scripts/` | `local.mjs` (the launcher) and `selah-map/` (the map generator) |
| `ops/` | Backup, restore, readiness and upgrade scripts; the Caddy configuration |
| `db/init/` | Creates the database roles on first start |
| `docs/` | All documentation (section 2) |
| `report/` | The course report, its change list and its figures |
| `.github/` | CI and Dependabot settings |

**How a request flows.** Page → route handler (through `route()`) → service → Postgres. The permission is checked twice: `authorize()` with `apps/web/src/authz/policy.ts` in the app, and row-level security in the database. AI calls go `apps/web/src/services/ai-client.ts` → `services/ai` → Ollama. Slow AI work runs as jobs, one model run at a time.

**Tech stack.**

| Area | What is used |
|---|---|
| Web app | Next.js 16 (App Router), React 19, TypeScript |
| UI | Tailwind CSS 4, shadcn/ui, Animate UI, Radix and Base UI, Motion, lucide icons, IBM Plex Sans Arabic, next-themes |
| Languages | next-intl; Arabic first, right-to-left; English on the same screens |
| Validation | Zod on every request |
| Database | PostgreSQL 16 with pgvector, row-level security; Drizzle ORM and drizzle-kit |
| Sign-in | Better Auth (sessions, authenticator codes, one-time links) |
| File storage | S3-compatible private bucket: RustFS in Docker |
| Virus scan | ClamAV in its own container |
| PDF | Gotenberg (Chromium) in its own container with no route out |
| Mail | Nodemailer over SMTP; Mailpit catches mail locally |
| AI service | Python FastAPI |
| Models | Answers: `qwen3.5:4b` locally through Ollama (a hosted OpenAI-compatible model is possible by setting, for sample data only). Search: `bge-m3`, always local |
| Text from files | poppler `pdftotext` for PDF; own readers for Word, PowerPoint and Excel |
| Edge | Caddy; optionally Cloudflare Tunnel |
| Containers | Docker Compose |
| Tests | Vitest (unit, database, scanning), Playwright with axe-core (end-to-end), pytest (AI service) |
| CI | GitHub Actions: lint, type check, unit tests, build, security check, database tests on real Postgres, scanning tests on real ClamAV, AI service tests |

Target server: a Linux machine with a GTX 1050 and 16 GB of memory, everything in Docker. The model runs on the processor there. The server is not running Selah yet.

---

## 5. Every feature

The ids F01 to F30 are the ones in `docs/system-map.md`: 29 features (F01 to F12 and F14 to F30) and 8 sub-features (F13 and F21.1 to F21.7). The ids in brackets (A1, W3 and so on) are the same features in `docs/future/selah-target.md`. For the full list of a feature's files, tables and tests, open its heading in the system map.

**Status words.** *Built*: on `main` and covered by tests. *Built with known gaps*: it works, and the gap list or the target document names something to fix (gap ids G01 to G70 are in `docs/team/gaps-and-priorities.md`). *Planned*: not built.

"Built" still means: sample data, one laptop, not used by real consultants or clients.

### 5.1 Access and privacy

| Id | Feature | What it does | Who uses it | Status | Main code |
|---|---|---|---|---|---|
| F01 (A1, A2, A9) | Sign-in, accounts and access | Invitation only. Password and authenticator code, or a one-time link by email for managers and owners. First-sign-in notices. People lists, access review every 90 days, switching a person off with a hand-over, erasing a person | Everyone signs in; firm admin and client admin manage people | Built with known gaps: a refused e-mail domain gives the wrong reason (G24); the access review refuses in English and loses the review (G29); two-step setup returns codes too early (G13); the erasure reason is shown to the client (G04) | `apps/web/src/services/accounts.ts`, `apps/web/src/services/handover.ts`, `apps/web/src/auth/auth.ts`, `apps/web/src/app/(auth)/` |
| F02 (A3) | Authorization core | One policy table says who may do what. `authorize()` asks five questions. The database repeats the rule with row-level security. A refusal looks like "Not found" | Not a screen: every role is judged here | Built with known gaps: the isolation sweep is unfinished (G06); "Not found" pages answer HTTP 200 (G07) | `apps/web/src/authz/authorize.ts`, `apps/web/src/authz/policy.ts`, `apps/web/src/server/http.ts`, `apps/web/src/services/principal.ts` |
| F13 (A4) | Who sees an item (audience picker), sub-feature of files and meetings | "Everyone except..." or "only these people" on a file or a meeting. It only takes people away. A left-out person sees no row, count, notice, mail or assistant passage | Firm staff on firm items; client admin on the client's own | Built | `apps/web/src/services/audience.ts`, `apps/web/src/components/audience-picker.tsx` |
| F05 (A5) | Departments | A client's departments cut across projects. A department-limited person sees only that department's work. Open work can be moved between departments | Firm admin and client admin manage; managers read their own | Built | `apps/web/src/services/client-overview.ts`, `apps/web/src/app/(app)/departments/` |
| F06 (A6) | Client groups (holdings) | A holding and its companies rolled up into one progress view. The firm names which client people may see the group | Firm admin manages; named client people read "our group" | Built | `apps/web/src/services/client-groups.ts` |
| F24 (A7) | Audit log | Append-only, hash-chained record of every step in plain sentences. Chain check and sealing jobs. CSV export. Client admins read their own company's log | Firm admin (all); client admin (own company) | Built with known gaps: a broken chain tells nobody (G14); old rows hold some private file names until the clean-up script runs (G08); CSV time is UTC (G68); refused erase calls not always audited (G70) | `apps/web/src/services/audit.ts`, `apps/web/src/services/audit-log.ts`, `apps/web/src/app/(app)/audit/`, `apps/web/scripts/audit-check.ts` |

### 5.2 Winning and setting up a client

| Id | Feature | What it does | Who uses it | Status | Main code |
|---|---|---|---|---|---|
| F08 (S1, S2, S3) | Inquiries and pitches | Public inquiry form. Firm inbox with numbered steps (owner, discovery, proposal, make a client). Conflict check, qualification, NDA marker, decline mail. Pitches for prospects | The public (form); firm admin decides; consultants work inquiries given to them | Built with known gaps: dialog defaults (G48), date fields cannot be typed (G49), no sign the decline mail went (G28), two words for "inquiry" (G66) | `apps/web/src/services/inquiries.ts`, `apps/web/src/services/intake.ts`, `apps/web/src/services/conflicts.ts`, `apps/web/src/app/(public)/inquiry/` |
| F04 (S4, S5, S7, S8) | Clients | The firm's record of a client: overview, people, setup, participation mode (full, restricted, firm-run), legal profile, staffing, join requests, lead and deputy changes with a handover note, contacts, watch | Firm admin (all clients); consultants on their clients; the client reads its own company | Built with known gaps: the client is not told on screen when the consultant changes (G15); join requests have no confirm or reason (G18); "Make lead" is hidden in a menu (G50); restricted mode was never run in a scenario | `apps/web/src/services/staffing.ts`, `apps/web/src/services/client-overview.ts`, `apps/web/src/services/client-profile.ts`, `apps/web/src/app/(app)/clients/` |
| F27 (S6, H3) | Firm settings, team and expertise | Reminder timing, stale days, retention, indicator grace. The firm's people with expertise profiles used to suggest leads. Team load table | Firm admin; each consultant edits their own languages and availability | Built (small wording gaps G43, G61) | `apps/web/src/services/firm-settings.ts`, `apps/web/src/services/expertise.ts`, `apps/web/src/services/team-load.ts`, `apps/web/src/app/(app)/settings/`, `apps/web/src/app/(app)/team/` |
| F07 (S9, S10) | Engagements and deliverables | The signed engagement, its end date and deliverables. A reminder before the engagement ends. The firm hands a deliverable over; the client confirms receipt or comments. Receipt is never acceptance | Firm admin, lead, deputy, staffed consultants hand over; the client's acceptor confirms | Built with known gaps: the firm is not told of a receipt (G21); the end reminder does not say what to do next | `apps/web/src/services/engagements.ts`, `apps/web/src/services/deliverables.ts`, `apps/web/src/app/(app)/engagements/`, `apps/web/src/app/(app)/deliverables/` |

### 5.3 The plan

| Id | Feature | What it does | Who uses it | Status | Main code |
|---|---|---|---|---|---|
| F09 (P1 to P6) | Projects, plan and recommendations | Client and internal projects. Findings, recommendations and actions. The client's formal answer to each recommendation. Draft and release of actions. Plan import from Excel or Word and export | Firm staff on the project write; the client reads what is shared; client admin and sponsor answer | Built with known gaps: "release now" defaults to ON (G40); drafts not marked on the plan (G53); nothing shown after an import (G30); import flags owners "unknown" when people are not yet on the project | `apps/web/src/services/plan.ts`, `apps/web/src/services/plan-changes.ts`, `apps/web/src/services/plan-import.ts`, `apps/web/src/services/responses.ts`, `apps/web/src/app/(app)/projects/` |
| F17 (P7) | Assessments and templates | Governance assessment: templates with versions and authors, answers with evidence, findings, retake and compare. Scores stay with the firm. Only a starter template ships | Firm staff conduct; template authors edit; clients read only what the firm shares | Built with known gaps: consultant guidance shown to the client (G12); sharing sends no notice (G19); finalising gives no warning on open questions (G41) | `apps/web/src/services/assessments.ts`, `apps/web/src/services/assessment-starter.ts`, `apps/web/src/app/(app)/assessments/`, `apps/web/src/app/(app)/templates/` |
| F20 (P8) | Organisation structure (org chart) | The client's structure as units, positions and holders, with draft and published versions. Drawn tree and PDF. Import from Excel, Word or a draft made from pasted text. It never changes who sees any work | Firm admin, lead, deputy, staffed consultants; client admin places people; managers see their branch; owners see "your manager" only | Built with known gaps: fixed in #215 but scenario 20 steps 10 to 12 not re-run (G38); a draft from pasted text gave 0 units (G37) | `apps/web/src/services/org-chart.ts`, `apps/web/src/services/org-chart-import.ts`, `apps/web/src/components/org-chart/`, `apps/web/src/db/schema/org-chart.ts` |

### 5.4 The action cycle

| Id | Feature | What it does | Who uses it | Status | Main code |
|---|---|---|---|---|---|
| F10 (W1 to W8) | Actions (the working cycle) | An action moves through eight stored states: draft, assigned, in progress, blocked, awaiting review, revision requested, verified complete, closed. Owner, evidence, review, second sign-off, date requests, "I am stuck", risk acceptance, comments, give to a colleague, reminders | Owners do the work and send it; firm staff review and verify, never their own work; client admin and managers accept risk | Built with known gaps: owner change tells only the new owner (G16); declining a date request carries no reason (G17); accept and sign-off are two steps (G44); "Start work" only opens (G45); silent disabled Sign button (G46); "Verified" used three ways in English (G60) | `apps/web/src/services/actions.ts`, `apps/web/src/services/evidence.ts`, `apps/web/src/services/action-owner.ts`, `apps/web/src/services/comments.ts`, `apps/web/src/authz/workflow.ts`, `apps/web/src/app/(app)/actions/` |
| F11 (W9) | Requests for documents and upload links | The firm asks the client for named documents. The client answers with a file or says it does not apply. A no-login upload link for one item | Firm staff ask; client people answer; anyone with the link uploads one file | Built (a client answering a request with a file was not run in a scenario) | `apps/web/src/services/info-requests.ts`, `apps/web/src/services/upload-links.ts`, `apps/web/src/app/(public)/upload/` |
| F12 (W10) | Files | Every file with versions, a label (shared, firm-only, client-private), an assistant switch, share and withdraw. Stored in object storage. Scanned by ClamAV before it is kept | Firm staff; client admin and managers; action owners see their own and their teammates' files | Built with known gaps: **G05, a new version keeps the assistant switch (privacy bypass, not fixed)**; a new version takes the new file's name (G55) | `apps/web/src/services/documents.ts`, `apps/web/src/services/files.ts`, `apps/web/src/services/storage.ts`, `apps/web/src/services/scan.ts`, `apps/web/src/components/file-explorer.tsx` |

### 5.5 Follow-up and meetings

| Id | Feature | What it does | Who uses it | Status | Main code |
|---|---|---|---|---|---|
| F03 (U1) | Home, one page per role | What waits for each person with its next step: reviews, decisions, late work, meetings, join requests, indicator values, deliverables to confirm | Every role | Built | `apps/web/src/app/(app)/page.tsx`, `apps/web/src/services/home.ts`, `apps/web/src/services/today.ts` |
| F28 (U3) | Oversight | The firm's lists across projects (late, blocked, stale, moved twice, sent back twice, no owner), the Projects table of counts, "remind the owner", weekly health history. Counts, never a health word | Firm admin and consultants on their clients | Built | `apps/web/src/services/action-board.ts`, `apps/web/src/services/insight.ts`, `apps/web/src/services/slips.ts`, `apps/web/src/jobs/health.ts` |
| F14 (U4, U5) | Meetings | Book, invite (calendar file), run. A live agenda from real work. Summary, decisions, follow-ups, transcript. Department and whole-project meetings | Firm staff book and run; client admin and managers book shared ones; invited people attend | Built with known gaps: decisions and follow-ups start shared with the client (G01); a department-limited manager's tab says "none" although she is invited (G26) | `apps/web/src/services/meetings.ts`, `apps/web/src/services/follow-through.ts`, `apps/web/src/app/(app)/meetings/` |

Reminders and the escalation ladder (U2) are part of F10 and F25: `apps/web/src/jobs/follow-ups.ts`.

### 5.6 Reports and numbers

| Id | Feature | What it does | Who uses it | Status | Main code |
|---|---|---|---|---|---|
| F15 (R1, R2) | Reports | A frozen progress report with a note and three templates (monthly progress, steering summary, closing summary). A monthly status pack drafted by a job. A second firm person approves; a person confirms the send; the client reads only then | Firm staff write; firm admin, lead or deputy approve; client admin and managers read once sent | Built with known gaps: sending gives the client no notice (G20); the PDF header date can show the previous day (G33) | `apps/web/src/services/report-send.ts`, `apps/web/src/services/status-pack.ts`, `apps/web/src/services/progress.ts`, `apps/web/src/app/(app)/reports/` |
| F16 (R3) | Business indicators | The client's own measures, typed or imported month by month, or read from a connected sheet. The firm links them to recommendations. One factual "moved away" notice per ended period. Always labelled "reported by the client, not verified impact" | Client admin and managers enter; firm admin and working consultants enter, link and check | Built with known gaps: the import button is hidden until a data mode is chosen (G54); the mute switch has no mail to mute (G56) | `apps/web/src/services/indicators.ts`, `apps/web/src/services/indicator-data.ts`, `apps/web/src/jobs/indicator-feeds.ts`, `apps/web/src/app/(app)/indicators/` |
| F29 (R4) | Exports and PDFs | Plan to Excel, client report, closure report, structure (A3 or A4), audit CSV. PDFs are made by Gotenberg from server-rendered pages in the reader's language | Whoever may read the thing exported | Built with known gaps: `?lang=en` is ignored (G39); the closure PDF total is off by one (G32) | `apps/web/src/services/exports.ts`, `apps/web/src/services/pdf.ts` |

### 5.7 The assistant

| Id | Feature | What it does | Who uses it | Status | Main code |
|---|---|---|---|---|---|
| F21 (I1 to I8) | Assistant (parent) | Answers only from what the asker may see, with citations that open. Drafts for people to send. It never approves, closes or changes anything | Firm staff; client admin and managers only when the firm offers it and the client admin consents; never action owners | Built with known gaps (see the sub-features) | `apps/web/src/services/assistant.ts`, `apps/web/src/services/ai-client.ts`, `apps/web/src/components/assistant/`, `apps/web/src/app/(app)/assistant/`, `services/ai/app/main.py` |
| F21.1 (I1) | Staff assistant | Ask across all your clients or one project. Progress draft, follow-up draft. Chats with retention | Firm admin, consultants (only on what they are staffed on) | Built with known gaps: median 117 s per answer on the test laptop (G69); of 19 scored answers 10 right, 3 partly, 6 wrong; a scanned page gave an invented answer (G35); "due this week" mislabelled (G36) | `apps/web/src/services/assistant.ts`, `apps/web/src/app/(app)/assistant/page.tsx` |
| F21.2 (I2) | Client assistant | Facts only, no legal rulings, "my deadlines", "who is my consultant", a facts-only progress draft; a daily limit | Client admin and client manager, when offered and consented | Built with known gaps: the AI notice says clients cannot use it (G02); the firm's card does not show that the client stopped it (G27); no answer was obtained in scenario 27 | `apps/web/src/services/client-ai.ts`, `apps/web/src/app/(app)/assistant/consent/page.tsx` |
| F21.3 (I3) | @-attach a file | Type @ to attach up to three files you can already see. Statuses explain files that cannot be read | Whoever may use the assistant | Built with known gaps: an unreadable attachment is answered as if it were another file (G34) | `apps/web/src/app/api/assistant/files/route.ts`, `apps/web/src/services/assistant.ts` |
| F21.4 (I4) | Progress draft and "Use as draft" | A facts-only progress draft. For firm staff, "Use as draft" opens the report page pre-filled; the report then goes through approval. The assistant never sends | Firm staff (to the report); client people get the draft in the chat only | Built with known gaps: the draft's numbers differed from the project page (G31) | `apps/web/src/app/(app)/assistant/draft/[messageId]/page.tsx`, `apps/web/src/services/report-send.ts` |
| F21.5 (I5) | Search index, masking and the AI service | Files are cut into passages, embedded (`bge-m3`) and searched by meaning and by keyword with permission filters and an Arabic spelling fold. Names are replaced by placeholders before text goes to a hosted model. One local chat model answers | Not a screen | Built with known gaps: a name that appears only inside a file is not masked, so real files go only to a local model (G09); short organisation names over-mask (G65); 8 of 89 questions missed the right passage | `apps/web/src/services/masking.ts`, `apps/web/src/services/ai-client.ts`, `apps/web/src/jobs/index-documents.ts`, `apps/web/src/jobs/extract-text.ts`, `services/ai/app/llm.py`, `services/ai/app/prompt.py` |
| F21.6 (I7, I8) | Slow AI work as background jobs | Translations, file summaries and the org chart draft are queued, run one at a time, and the screen polls for the result | Whoever started the job | Built (translation and summary jobs were not run in a scenario) | `apps/web/src/services/ai-jobs.ts`, `apps/web/src/jobs/ai-jobs.ts`, `apps/web/scripts/ai-jobs.ts`, `apps/web/src/services/translations.ts`, `apps/web/src/services/document-summaries.ts` |
| F21.7 (I6) | Number scanner | Before a passage is stored for the assistant, national IDs, Iqama numbers, IBANs, cards, phones, e-mails, passport and CR numbers are tagged. Counts per file are kept. The stored file never changes | Not a screen (firm staff see counts on the file) | Built (unit and database tests only; no scenario) | `apps/web/src/jobs/index-documents.ts`, `apps/web/tests/sensitive-numbers.test.ts`, `apps/web/drizzle/0114_number_scanner.sql` |

### 5.8 Closing and leaving

| Id | Feature | What it does | Who uses it | Status | Main code |
|---|---|---|---|---|---|
| F18 (C1, C2) | Project closing | A closing gate: the client asks, the lead starts, every open action is settled (handed over, deferred, withdrawn, waived), lessons, a three-question pulse, case-study consent. The admin closes. Read-only afterwards. Reopen with a reason. Closure report PDF | Client admin or sponsor ask; lead starts; firm admin closes and reopens | Built with known gaps: a reopened project sends no notice (G23); "Start closing" is only in a menu (G47); PDF total off by one (G32) | `apps/web/src/services/closure.ts`, `apps/web/src/services/pulse.ts`, `apps/web/src/services/case-study.ts` |
| F19 (C3) | Archiving a client | Archive with a grace period, an export pack with checksum and receipt, legal holds, retention purges. Archived clients are read-only | Firm admin; client people read and download during the grace period | Built with known gaps: an archived client is offered buttons that are then refused with the wrong reason (G25); no purge job was ever run in a test | `apps/web/src/services/offboarding.ts`, `apps/web/src/services/export-pack.ts`, `apps/web/scripts/purge-clients.ts` |

Handing over a firm leaver's work (C4) is part of F01: `apps/web/src/services/handover.ts`, `apps/web/src/app/(app)/leaving/`.

### 5.9 Help, notices and platform

| Id | Feature | What it does | Who uses it | Status | Main code |
|---|---|---|---|---|---|
| F22 (H1, A8) | Help, handbook and in-app tips | Client Help page (your consultants, write to the firm's management, common questions). A guide per role. Tooltips and first-visit lines. Legal pages and the security page | Client roles (Help page); everyone (guide, tips) | Built with known gaps: the AI notice is wrong about the client assistant (G02); the security page lists a backup that does not exist yet (G03); legal texts not reviewed by a lawyer (G10) | `apps/web/src/services/help.ts`, `apps/web/src/app/(app)/help/`, `apps/web/src/components/guide-view.tsx`, `apps/web/scripts/handbook-copy.ts` |
| F23 (H2) | Notifications and mail | In-app bell and mail queue. A notice is a line and a link, never content. Per-person mail choices and mutes. Work mail is held 20:00 to 07:00 and on Friday. The sender checks the recipient again before sending | Everyone (own notices only) | Built with known gaps: a held mail shows no sign (G22); English readers get Arabic first and the invitation names nobody (G62); no sending domain yet | `apps/web/src/services/notifications.ts`, `apps/web/src/jobs/mail.ts`, `apps/web/scripts/send-mail.ts`, `apps/web/src/app/(app)/notifications/` |
| F25 (H4) | Scheduled jobs | One loop: index files, delete stored objects, seal and check the audit chain, ops alerts. Daily health, indicator feeds, reminders, purges. Monthly metrics and status packs | Not a screen | Built (run by hand in tests; not scheduled on any server) | `apps/web/scripts/jobs.sh`, `apps/web/src/jobs/`, `apps/web/src/app/api/schedule/route.ts` |
| F26 (H7) | Pre-go-live script | One-time clean-up of old audit and activity rows that hold private file names | The operator | Built, **not run** (run once on the live database before go-live) | `apps/web/scripts/pre-go-live/clean-private-names.ts`, `apps/web/src/jobs/clean-private-names.ts` |
| F30 (H5, H6, H9, H10) | Platform, deployment and test harness | Docker services, backup and restore scripts, CI, the local launcher, the walkthrough seed, end-to-end specs, the maps | Operators and developers | Built with known gaps: not deployed; no staging server; backups not proven (no second disk, no drill); the tunnel never tested live; dialogs ignore early clicks (G59) | `docker-compose.yml`, `scripts/local.mjs`, `ops/`, `.github/workflows/ci.yml`, `scripts/selah-map/build.mjs` |

Design rules and accessibility (H8) live in `docs/ui-guidelines.md`. Accessibility is partly done: names are missing on the logo link, radios and checkboxes (G64) and dark-mode switches are hard to see (G63).

### 5.10 Planned features (not built)

The 17 planned features of `docs/future/selah-target.md`. None has a date. Each must first be shown to be needed.

| Id | Feature | Note |
|---|---|---|
| U6 | Stuck or overloaded lanes | Planned first: database queries only, no model. No score or ranking of a person |
| R7 | The client's own report page | No model needed. Among the first to build |
| I10 | Save an assistant answer as a note | No model needed |
| I9 | Text recognition for scanned pages | A scanned page is invisible to the assistant today |
| U7 | Concern flags (facts, no score) | Not designed: which facts count and who sees them are open questions |
| I11 | "What changed" and the meeting brief | Waits for the value test |
| I12 | Meeting summary draft; the assistant reads summaries | Proposal only |
| R5 | Indicator help | Needs the shared model; after the value test |
| P9 | Assessment help | Planned last; depends on the reference library |
| I13 | Reference library | Needs a licence check of each source first |
| R6 | Own report templates and a richer editor | Research first |
| U8 | Decisions list and calendar screen | Proposal only |
| C5 | Guided renew step | Proposal only |
| C6 | Reason a contract ended | Proposal only |
| C7 | Pause state for a project | Proposal only |
| C8 | Re-check results at 6 and 12 months | Proposal only |
| H11 | Assistant value test | Prepared (tasks, answer keys, score sheet); not run |

Also written down as not built (in `docs/handoff.md` section 4 and `docs/progress-checklist.md`): deliverable versions with client acceptance, a Saudi working calendar, a change request log, workstreams, a steering meeting across projects, single sign-on, inviting client people straight from an inquiry.

**Excluded by decision:** weighting formulas, automatic impact claims, consultant rankings, AI compliance rulings, enterprise-wide KPI dashboards, HR or finance systems, strategy generation, training a model, per-vendor connectors, graph retrieval, hosting calls, a mobile phone layout, invoicing.

---

## 6. Roles and permissions

### 6.1 Firm roles

| Role | In short |
|---|---|
| Firm admin | Sees every client and project. Adds clients, names leads, does the final close, archives. Does not see client-private files. Cannot review their own work |
| Lead consultant (one per client) | Sees all of that client's projects. Staffs them, approves join requests, starts closing, approves reports, publishes the structure |
| Deputy (optional) | Everything the lead can do on that client. A backup; the lead stays accountable |
| Consultant | Sees only the projects they are staffed on, plus a list of client names. Writes the plan, reviews evidence, runs meetings. Never reviews or closes their own work |
| Observer | Reads one project. May add notes on its actions. Changes nothing else |

### 6.2 Client roles

| Role | In short |
|---|---|
| Client admin | Sees all of their own company. Invites people, answers recommendations, signs risk acceptance, agrees to the client assistant, reads the company's audit log |
| Client manager | Company-wide work plus their own departments. May be named sponsor (answers recommendations, gets the last escalation) or coordinator on a project |
| Action owner | Sees only their own actions and the files shared with them. Never sees others' actions or how many there are. No assistant |
| Contact without an account | Recorded by the firm. Cannot sign in |

In code the roles are `firm_admin`, `consultant` (lead, deputy, staffed, observer), `client_admin`, `client_manager`, `action_owner`. Three participation modes: full (any client role), restricted (up to two client admins; their uploads stay private from the firm until shared), firm-run (no client accounts; the consultant records progress and a second person must review).

### 6.3 The two permission layers

1. **In the app.** Every route is built with `route()` and every service calls `authorize()`. It checks five things: which organisation you belong to, your role, which projects you are on, what you are assigned, and how private the record is. The table of who may do what is `apps/web/src/authz/policy.ts`. A test fails if a route skips it (`apps/web/tests/route-guard.test.ts`).
2. **In the database.** Postgres row-level security repeats the rules for the app's database role, so one missed check in the code cannot leak another client's rows. New tables have no grants until someone adds them.

A change to who may see or do something touches three places in one pull request: `policy.ts`, the service, and the database rule, each with a test run as the wrong user. Details: `docs/authorization.md` and `docs/rules.md`.

---

## 7. Security, privacy and AI safeguards

| Safeguard | What it does | Where |
|---|---|---|
| Row-level security | The database itself refuses another client's, project's or department's rows, firm-only work, drafts and closed projects | `apps/web/drizzle/` (policies), tests in `apps/web/tests/db/` (for example `rls.test.ts`, `privacy-leaks.test.ts`, `classification-leaks.test.ts`) |
| "Not found" for refusals | A forbidden record and a made-up id look the same. (The page answers HTTP 200 today; G07) | `apps/web/src/server/errors.ts`, `apps/web/src/app/(app)/not-found.tsx` |
| Audit hash chain | The audit log is append-only. Each entry is chained to the one before by a hash. A nightly job checks the chain and another seals new entries | `apps/web/src/services/audit.ts`, `apps/web/scripts/audit-check.ts`, `apps/web/scripts/audit-seal.ts`; `docs/security.md` |
| File labels and the audience picker | Shared, firm-only, client-private; plus "everyone except" or "only these" | F12, F13 |
| Upload scanning | Every upload is scanned by ClamAV before it is kept. An infected file is refused and audited. Zip bombs are refused before inflating. Size limit 20 MB | `apps/web/src/services/scan.ts`, `apps/web/tests/scan/scan.test.ts`, `apps/web/tests/office.test.ts` |
| Masking | Names of people and organisations are replaced by placeholders before text goes to a hosted model. Masking **fails closed**: if the app and the AI service disagree about whether the model is local, masking stays on | `apps/web/src/services/masking.ts`, `apps/web/tests/masking-on.test.ts` |
| Number scanner | Personal numbers are tagged in everything stored for or sent to a model, local or hosted | F21.7 |
| Local model | Answers come from `qwen3.5:4b` on the firm's own machine. Embeddings (`bge-m3`) are always local. **Rule: real client files go only to a local model** | `services/ai/app/llm.py`, `docs/assistant.md` |
| The database filters, never a model | The permission filter runs inside the search query and under row-level security. The AI service has no database credentials | `apps/web/src/authz/retrieval.ts`, `apps/web/src/services/assistant.ts` |
| Citation check | The AI service drops invented citations, refuses heading-only answers and marks malformed output as ungrounded | `services/ai/app/main.py`, `services/ai/tests/test_service.py` |
| Consent switches | The firm offers the client assistant per client; the client admin consents or stops it. Each file has an assistant switch (only the uploader or an admin may switch it on; anyone on the owning side may switch it off). Meeting transcripts need consent and are deleted on schedule. Case-study consent at closing. Terms, privacy and AI notices accepted at first sign-in | `apps/web/src/services/client-ai.ts`, `apps/web/src/services/consent.ts`, `apps/web/drizzle/0108_privacy_batch.sql`, `apps/web/src/services/case-study.ts` |
| Sign-in protection | Invitation only; authenticator code for firm staff and client admins; at most 10 tries per account in 15 minutes | `apps/web/src/auth/attempts.ts`, `apps/web/src/authz/two-factor.ts` |
| Retention and deletion | Chats, transcripts, closed inquiries and archived clients are purged by jobs; legal holds stop a purge; a person can be erased | `apps/web/scripts/purge-chats.ts`, `purge-transcripts.ts`, `purge-inquiries.ts`, `purge-clients.ts`, `purge-minimal.ts` |
| One model run at a time | Slow AI work is queued so the machine is never asked for two answers at once | `apps/web/src/jobs/ai-jobs.ts` |

The mapping to OWASP ASVS 5.0 and the OWASP LLM Top 10 is in `docs/security.md`.

**Known holes, stated plainly.** G05 (a new file version keeps the assistant switch). The isolation sweep is unfinished. No outside penetration test. Legal texts not reviewed by a lawyer. A name that appears only inside a file is not masked. Old audit rows keep some private file names until the clean-up script runs.

---

## 8. Testing and quality

### 8.1 The suites and the latest counts

Latest full run: **22 November 2026**, `main` at `d57b778`, on the lead's laptop copy (`SELAH_INSTANCE=lead npm run test:all`, Windows 11, Docker Desktop, `TZ=UTC`). Sources: `docs/review/final-status.md` section 3 and `docs/team/testing-guide.md`.

| Suite | Where | Protects | Result |
|---|---|---|---|
| Lint and type check | `apps/web` | Code rules; pages cannot import the database | Pass |
| Unit | `apps/web/tests/*.test.ts` (78 files) | Permission rules in code, screen words, file readers, the number scanner, the route guard | 1,188 tests: 1,185 passed, **1 failed** (environment), 2 skipped |
| Database (row-level security) | `apps/web/tests/db/*.test.ts` (100 files) | The database rules, acting as each kind of person | 1,492 passed |
| Upload scanning | `apps/web/tests/scan/scan.test.ts` | Infected files refused, with a real ClamAV | 6 passed |
| AI service | `services/ai/tests/` (2 files, 78 test functions) | Answer check, citations, prompt wrapping, model settings | 181 passed |
| End-to-end | `apps/web/e2e/` (13 spec files, 71 tests) | Whole flows in a browser on the full Docker stack; a crawl of every screen for 7 roles in Arabic light and English dark with axe | 19 to 20 November: **67 passed, 1 failed, 3 not run**, 35.3 minutes. Not run by `test:all` in a named copy |
| Labelled test set | `apps/web/scripts/assistant-eval/` | Retrieval and answer quality | 19 November: right passage sent for 81 of 89 questions (91%); 0 passages from another project in 118 questions; 20 full answers: 10 right, 3 partly, 6 wrong, 1 not finished; one reviewer |

About 460 of the roughly 2,283 static test cases are denial tests (a wrong user is refused). That is an estimate from a sample, not a count.

How to run each suite, by hand, is in `docs/team/testing-guide.md` section 2. Short version from `apps/web`: `npm run lint`, `npm run typecheck`, `TZ=UTC npm test`, `npm run test:db` (needs a test database), `npx drizzle-kit check`; in `services/ai`: `python -m pytest -q`.

### 8.2 Scenarios 1 to 34

A scenario is a real task done step by step on the screens, by the right person, with "should be denied" checks. Reports are in `docs/review/scenarios/`; screenshots in `C:\Projects\selah-scenario-shots\`.

| Set | When and where | Result |
|---|---|---|
| 1 to 21 | 20 November, on four copies: A, B, C in Arabic, D in English at 768 px dark | All run except 19. Failed steps: 1/13 (later fixed, see scenario 31), 5/4, 9/4, 13/5 (numbers), 15 English/3d, 18 English/0c, 20/10 to 12 (fixed in #215, **not re-run**). No privacy finding |
| 19, the isolation sweep | Cut off twice | **Not finished.** No report exists |
| 22 to 34 | 23 November, on the lead's copy (port 3010), Arabic desktop | All "should be denied" checks refused as expected. **One privacy finding: G05** (scenario 32). The assistant gave no answer on that copy, so assistant quality was not tested there |

| # | Scenario | # | Scenario |
|---|---|---|---|
| 1 | New client from first contact to a plan | 18 | English, dark mode, tablet (768 px) |
| 2 | The everyday cycle | 19 | Isolation sweep (not finished) |
| 3 | Evidence sent back twice | 20 | Structure, from a slide to a printed chart |
| 4 | Blocked action and accepted risk | 21 | A file and a meeting kept from one person |
| 5 | Asking for more time, twice | 22 | Governance assessment |
| 6 | The lead leaves | 23 | Inquiry to discovery, and a pitch |
| 7 | Unhappy client, consultant switch | 24 | Excel import and export |
| 8 | Firm-run client with no accounts | 25 | Deliverable receipt |
| 9 | Someone leaves the client company | 26 | Indicator moved away |
| 10 | Steering meeting | 27 | Assistant switches and consent |
| 11 | The monthly report | 28 | Sign-in, links, lock-out, two-step |
| 12 | Business indicators | 29 | Audit log |
| 13 | The assistant on both sides | 30 | Retention, erasing, legal hold |
| 14 | Closing a project | 31 | Team load, expertise, second reviewer |
| 15 | Offboarding a client; end reminder | 32 | File versions and upload scanning |
| 16 | A holding group | 33 | Notifications and mail hours |
| 17 | A busy Monday morning | 34 | Legal pages, upload link, join request, access review |

**Caveats that matter for the report.** The scenarios were run by browser scripts on development servers, not by hand, and not by consultants or clients. A few steps used database shortcuts, each named in its file. For Chapter 5, team members must re-run them by hand on a production build.

**Never tested by anyone:** restricted-client mode, the number scanner in a scenario, the pre-go-live script on real rows, translation on demand, Word import, template building, converting a pitch, a client answering a document request, scanner-down behaviour, mail digests, any purge job, forced two-step, the isolation sweep.

### 8.3 Known flaky or environment-dependent tests

| Test | What happens | What to do |
|---|---|---|
| `apps/web/tests/masking-on.test.ts`, "is true only when the service answers local: true" | Reads the machine's `AI_SERVICE_URL`. In a named copy the request goes to that copy's AI service instead of the test's address. **This is the one failure of 22 November.** It passes in CI | Make the test override the setting. Not an application fault |
| `apps/web/tests/db/org-chart-copy-ids.test.ts` and the other org chart database files (`org-chart`, `org-chart-editor`, `org-chart-tree`) | The repository's records name `org-chart`, `org-chart-editor` and `org-chart-tree` as hitting the 10-second setup limit on a busy machine. `org-chart-copy-ids` (added with #215) belongs to the same family and is reported as flaky in the same way; no written record of a failure was found in the repository, so note the conditions when you see it fail | Run with `--hookTimeout 120000 --testTimeout 120000` and nothing else running |
| Database setup in general (`department-move`, `indicator-data`, `status-pack`, `dead-links`, `metrics`, `deliverable-receipts`, `follow-through`, `assessments`) | Setup times out when lint, a dev server, an AI service or another suite shares the machine | Same remedy |
| `apps/web/tests/db/ops-check.test.ts`, "not checked for 40 hours" | Got 39 once (timing). Passes alone | Re-run |
| `apps/web/tests/db/sign-in-links.test.ts` | Timed out once under load. Passes alone | Re-run |
| `apps/web/tests/privacy-address.test.ts` | Scans the file system; timed out once beside another job | Re-run alone |
| `apps/web/tests/office.test.ts`, "refuses zip bombs before inflating them" | Timed out once while lint ran | Re-run alone |
| `apps/web/tests/extract-text.test.ts` | Two tests run only when `pdftotext` is installed. These are the 2 skipped tests | Install poppler to run them |
| Tests with fixed dates | `main` went red on 16 November when the calendar passed a seeded date (#150, #155, #185) | Use `TZ=UTC`; use relative dates in new tests |
| `apps/web/e2e/assistant.e2e.ts` | Written for a hosted model. With the local model 1 failed and 3 did not run | Adapt to the local model |
| End-to-end, other | Sign-in setup takes 8.4 minutes (rate limit). A second run on the same database trips the conflict search. The "owner gets a mail" test depends on mail hours (it now releases the hold). On Windows `pdftotext` needs `-enc UTF-8` | Use a fresh database |
| The labelled test set | Needs its own database: two runs sharing one wiped each other's seed | Give it its own database |

### 8.4 What was measured, and what was not

| Measure | Figure | Note |
|---|---|---|
| Assistant answer time | Median 117 s (12 s to 350 s), 20 answers | Laptop processor only (Intel i7-13700H, 32 GB); the graphics card was not used. Not measured on the server |
| Search time | 0.74 s median | Same laptop |
| Page audit | 778 screens per language, 14 accounts; final capture 4,753 screens, 0 failures | |
| Page response times | **Not measured** on a production build | Only development-server figures exist |
| Number scanner speed | **Not measured** as a run | Tests assert bounds only |
| Time saved by the assistant | **Not measured** | The value test has not been run |

---

## 9. History

### 9.1 Phases

| When | Phase | What happened |
|---|---|---|
| 20 to 23 October 2026 | Foundation (#1 to #44) | Shell and project model, rules and APIs, theme, sign-in with two-step, mail, assessments, meetings, the assistant with hybrid search and masking, files, the end-to-end suite, the migration squash (#38), rules catalogue (#40), import and export (#41), two review rounds |
| 23 to 24 October | Wave 1 (#58 to #107) | Several projects per client, engagement record, intake, client roles, information requests, closing gate, people leaving, departments, offboarding, audit log with hash chain, legal notices, backups, readiness, the way in, observers, comments, slip history, oversight, status pack, deputy |
| 24 October | Waves 2 and 3 (#108 to #123) | Client groups, closing pulse, case-study consent, sign-in links, upload links, the one-command launcher (#115), review fixes, Today page, Help, the client assistant |
| 24 to 30 October | Polish and extras (#124 to #138) | Floating assistant card, Animate UI, second sign-off (#130), team load (#131), business indicators (#132, #138), the walkthrough (#134), streamed answers (#136) |
| 4 November | Hand-off guide (#146) | `docs/handoff.md` |
| 16 to 22 November | The review run (#150 to #235) | Page audit and Gate A; batches 0 to 5; two approved features (audience picker, org chart) and two small ones; help and handbook; privacy fixes; Gate B; the local model, Arabic search, AI jobs and the number scanner; scenarios 1 to 21; the maps; the three team documents |
| 22 to 24 November | Documents and the report (#241 to #254) | Final status, testing guide, target product, scenarios 22 to 34 and the gap list, the report with Chapter 4 |

Development stopped on 22 November for the report. Nothing in the app has changed since #235 (the last code change is a dependency update).

### 9.2 Gates and decisions

| Gate | Date | What was decided |
|---|---|---|
| Gate A | 17 November | Eight decisions after the page audit: D1 give an action to a colleague; D2 remove Trace, Today becomes the home, Oversight becomes filters on one Actions list; D3 six status words, "Verified" and "Closed" stay apart; D4 a consultant changes indicators only when staffed or as lead or deputy; D5 counts instead of an "Off track" label; D6 clients do not see draft actions until released; D7 the firm's name comes from its record, never from code; D8 department-limited people see nothing by title from other departments |
| Gate A follow-ups | 17 November | The agenda follows the meeting (option C); action owners see only their own actions; indicator links are firm-only; two features approved: the audience picker and the org chart; two small additions: deliverable receipt and the indicator "moved away" notice |
| Gate B | 19 November | Every recommendation on the list accepted. The owner runs the value test alone. `qwen3.5:4b` as the local model. Rules: keep it light, keep it fast; plain rules and SQL before AI; a reranker only if the test set shows it helps (it did not, so none was built) |
| Gate C | Not reached | Waits on the isolation sweep and the scenario report. The owner then decides whether to go on to the go-live list |

Earlier key decisions (October) are in `docs/handoff.md` section 10: one client can have many projects; only firm admins add clients and close client projects; consultants never verify their own work; assessment scores stay firm-only; restricted mode shows the firm nothing about private files; upload links only for single request items; self-hosted storage; the tunnel for sample data and direct hosting before any real file.

Sources: `docs/review/lead-log.md`, `docs/review/decisions/`, `docs/review/unfinished-assessment.md`, `docs/review/final-status.md` section 1.

### 9.3 Main pull requests by theme

231 pull requests are merged. The full list: `gh pr list --repo Fahadalbassam/Selah --state merged --limit 300`.

| Theme | Pull requests |
|---|---|
| Foundation and rules | #1, #2, #5, #14, #25, #38 (migration squash), #40 (rules catalogue) |
| Sign-in, accounts, people | #7, #8, #20, #81, #84, #113 |
| UI system | #3, #4, #26, #124 to #128, #133, #135 |
| Intake and clients | #18, #64 to #71, #109, #110 |
| Plan, actions, follow-through | #22 to #24, #35, #36, #59, #62, #76, #96, #99, #100, #130 |
| Requests, files, upload links | #28, #29, #61, #72 to #74, #114 |
| Meetings | #10, #11, #15 |
| Reports, metrics, oversight | #17, #101 to #103, #119, #131 |
| Indicators | #132, #138, #167 |
| Assessments | #6, #13, #58 |
| Closing, leaving, offboarding | #79, #83, #89, #111, #112, #118 |
| Departments | #27, #80, #85, #88, #97 |
| Assistant (October) | #12, #31 to #33, #37, #63, #122, #123, #125, #136 |
| Audit, legal, operations | #77, #84, #86, #87, #91 |
| Launcher, walkthrough, second copy | #115, #134, #151 |
| Review batch 0: bugs and privacy leaks | #150, #153, #155, #156, #158, #160, #161, #163, #165, #173 |
| Review batches 1 to 5: simpler screens | #176, #177, #178, #179, #180, #182, #184, #188 |
| Who sees an item (audience picker) | #162, #175 |
| Org chart | #168, #172, #181, #183, #186, #215 |
| Deliverable receipt | #171 |
| Help and handbook | #189, #190, #194 |
| Privacy and permission fixes (phase 3) | #192, #193, #197, #200, #203, #205 |
| Report flow | #201, #204, #206 |
| Client and staff workflow fixes | #196, #198, #199, #202 |
| Local model and section 7 | #191, #207, #208, #209, #211, #213 |
| End-to-end on the production-like stack | #34 (first suite), #210 |
| Docs, maps and scenario reports | #214, #217 to #225, #241 to #245 |
| Course report | #246 to #254 |
| Dependency updates merged | #46, #49 to #52, #139 to #144, #149, #158, #230, #231, #233 to #235 |

### 9.4 Migrations

- Files live in `apps/web/drizzle/`. There are 103 SQL files.
- `0000_baseline.sql` is the squash of the first 53 migrations (#38). Numbers then restart at 0001. Some numbers are skipped (for example 0026 and 0035 to 0043); that is normal here.
- The latest is **`0115_org_chart_copy_ids.sql`** (#215). **The next free number is 0116.**
- Ones to know: `0056_sign_in_links`, `0076_drafts_hidden` and `0077_agenda_drafts` (D6), `0081_owner_actions`, `0097_org_chart_editor`, `0106_classification_leaks` (leak fixes), `0108_privacy_batch` (file assistant switch rule), `0109_lead_change_end_reminder`, `0110_report_approval`, `0111_owner_not_full_client_admin`, `0112_arabic_search`, `0113_ai_jobs`, `0114_number_scanner`, `0115_org_chart_copy_ids`.
- Rules (from `CLAUDE.md`): one new file numbered after the last entry in `apps/web/drizzle/meta/_journal.json`; the journal `when` later than the previous; the snapshot's `prevId` equal to the previous snapshot's id; never edit a migration that is on `main`. If two open pull requests have the same number, the second to merge renumbers. `npx drizzle-kit check` must be clean.
- Four migrations need care on a live database: 0109 (size the reminders first), 0112 (exclusive lock on the assistant's passages; about 4 minutes per 100,000 passages on the laptop), 0114 (re-index; an estimate of 3.5 hours per 10,000 files), 0115 (run with the app stopped). See `docs/operations.md`, "Before go-live".

---

## 10. What is open

### 10.1 G05 and the first batch of fixes

**G05 comes first.** A new version of a file keeps the assistant switch (`apps/web/src/services/documents.ts`, `aiIndexable: old.aiIndexable`). The uploader-or-admin rule in `apps/web/drizzle/0108_privacy_batch.sql` fires only on UPDATE. So any staffed firm consultant or a client manager can put new content into the assistant without consent, and the personal-number notice is skipped. Fix: a trigger on INSERT of a version that sets the switch off unless the uploader may switch it on, with a test that fails before the fix, and an independent review. It needs migration 0116.

The first batch, one short pull request each, in this order (`docs/team/gaps-and-priorities.md` section 5):

| # | Gap | Fix |
|---|---|---|
| 1 | G05 | The trigger above |
| 2 | G01 | Meeting decisions and follow-ups default to firm-only; label the switch |
| 3 | G02, G03 | Correct the AI notice and the security page; bump the notice version |
| 4 | G04, G70 | Hide the erasure reason from the client; audit every refused erase |
| 5 | G14 | Tell the firm admins when the audit chain breaks |
| 6 | G06, G07 | Return a real 404 for "Not found" pages, then re-run the isolation sweep |
| 7 | G31, G32, G33 | Wrong numbers in the progress draft and the closure PDF; the PDF date |
| 8 | G34 | Say when an attachment was skipped |
| 9 | G16, G19, G20, G21, G23 | The missing notices |
| 10 | G42 | Translate server messages in one place |
| 11 | G40 | "Release now" defaults to off |

The whole list: 70 gaps (14 high, 29 medium, 27 low; 36 logic, 34 polish).

### 10.2 The go-live list

Every row is open. Source: `docs/team/src/03-selah-production-path.md` sections 5A and 7A; commands in `docs/operations.md`.

| # | Item |
|---|---|
| 1 | G05 fixed, with a test and an independent review |
| 2 | The isolation sweep finished (after G07), with a report in the repository |
| 3 | A staging server, and the end-to-end suite run on it (adapt the assistant tests first) |
| 4 | Timings on the real server: pages on a production build, assistant answers, indexing, memory under load |
| 5 | The tunnel tested live with a real token |
| 6 | A sending domain on the firm's side with SPF, DKIM and DMARC |
| 7 | A second backup disk and a key kept off the server |
| 8 | One restore drill done and its time written down; `ops/readiness.sh` green |
| 9 | An outside penetration test (the firm decides if it is required) |
| 10 | Legal review of the terms, privacy notice, AI notice and data agreement; hosting place and retention periods confirmed |
| 11 | The clean-up script run once on the live database (`pre-go-live:clean-private-names`), and the migration steps for 0109, 0112, 0114 and 0115 |
| 12 | The direct way in instead of the tunnel; the rule "real client files only to a local model" written into the deployment guide |
| 13 | Scenario 20 re-run after #215; every failed step re-run; the scenario report; then Gate C |

Also open: scheduled jobs on a server, alerts that reach a real inbox, accessibility checks (R7 in `docs/progress-checklist.md`).

### 10.3 The isolation sweep (scenario 19)

Not finished. It was cut off twice. No report file exists. What it is: a reviewer opens every record's address as every account that must get "Not found", on every copy, and also checks search, the bell, mail, exports and PDFs per account. What exists: the address lists `docs/review/scenarios/urls-A.json`, `urls-b.json` (partial), `urls-C.json`, `urls-D.json`, and the 45 rows of `docs/walkthrough.md` section 6. Do G07 first (a real 404), so the sweep can tell a refusal from a page. It must be run by someone other than the author of the feature. Until it is done, "no privacy finding" rests on the tests and on the checks inside each scenario.

### 10.4 The value test

Not run. `docs/value-test.md` holds six tasks with answer keys; `docs/value-test-score-sheet.csv` is the empty score sheet. As designed it is a single-tester trial (the owner, with and without the assistant, local model only). For Chapter 5 run it with several testers who did not build the assistant. Until then there is no time-saving figure.

### 10.5 Open Dependabot pull requests

13 are open on 30 November (`gh pr list --repo Fahadalbassam/Selah --state open`).

| PR | Update | Note |
|---|---|---|
| #226 | rustfs 1.0.4 to 1.0.6 | Image update. CI does not run the Docker images; needs the full-stack check |
| #232 | caddy 2.11.7 to 2.11.9 | Same |
| #255 | cloudflared 2026.10.4 to 2026.11.2 | Same, and the tunnel has never been tested live (replaces the closed #229) |
| #259 | ollama 0.40.6 to 0.40.18 | Image update; check the assistant after it |
| #257 | gotenberg 8.39.0 to 9.9.3 | Major version (replaces the closed #228, whose database check failed); run the PDF tests |
| #227 | node 22-alpine to 26-alpine | Major version. The database check was failing on 22 November |
| #256 | fastapi 0.163.1 to 0.165.0 (AI service) | Opened 27 November; not reviewed |
| #258 | pydantic 2.12.3 to 2.14.4 (AI service) | Opened 27 November; not reviewed |
| #260 | web minor-and-patch group, 7 updates | Opened 27 November; not reviewed (replaces the closed #240) |
| #236 | eslint 9 to 10 | Deferred by the owner: the Next lint plugins do not declare eslint 10 support |
| #237 | vitest 4 to 5 | Checks were failing; the triage found it needs `vite` added as a dev dependency |
| #238 | @types/node 22 to 26 | The runtime is Node 22; type check failed. Likely close |
| #239 | undici 7 to 8 | The web check was failing; cause not recorded |

Earlier triage and the reasons for past closes: `docs/review/work/dependabot-triage.md`. The statuses above for #227 and #236 to #239 are from 22 November; look at each pull request's checks before acting.

### 10.6 The 34 open questions for the firm

They are in `docs/future/selah-target.md` section 6, each with who decides. They are decisions for the firm or the client; the team must not decide them. By group:

| Group | Questions |
|---|---|
| Contract changes: early end, pause, cut in scope, non-payment, renewal | 1, 2, 3, 4, 8 |
| People: a consultant who falls short, lead change, a request for another consultant, the sponsor leaves, a person leaves, restructure | 5, 6, 7, 9, 10, 11 |
| Reviews and evidence: a disputed review, conflicting or late evidence, declining a date request, after the last escalation step | 12, 13, 14, 15, 16 |
| The assistant: reporting a wrong answer; is about a minute per answer acceptable | 17, 18 |
| Breach and data: wrong-client uploads, retention periods, early deletion, where real data is hosted | 19, 20, 21, 22 |
| Planned features: indicator sources, the firm's assessment template, lanes, concern flags, the reference library's licences | 23, 24, 25, 26, 27 |
| Operations and legal: who operates the server and holds the backup key, who reviews the legal texts, the mail domain, single sign-on | 28, 29, 30, 31 |
| Other: risk acceptance for a firm-run client; a re-check at 6 and 12 months | 32, 33 |
| Gate C: go on to the go-live list or not | 34 (the product owner) |

### 10.7 The report's open notes

From `report/changes.md`, "Notes from the run-through". Not changed in the report; for the team to decide.

1. Figure 4.10 counts 47 features, but the report no longer lists them. Keep it as a summary with one sentence, or remove it.
2. Section 2.3.4 has an informal tone in places. Reword it.
3. Section 2.4 refers to "the software comparison", but the chapter has none.
4. The title page date says October 2026.
5. There is a blank page before Chapter 6.
6. The non-functional requirements in 3.3.4 have no numbers. Number them (NFR-01 to NFR-07) so Chapter 5 can trace tests to them.
7. Chapters 5 and 6 are still the template's instruction text.

Also: the requirements map in `docs/team/testing-guide.md` section 5 uses labels from an old draft (PF1 to PF9, PP1 to PP8). Redo it against FR-01 to FR-22.

### 10.8 The Chapter 5 plan

The full plan is in `report/changes.md`, "What Chapter 5 should cover next semester". In short:

- **Three rules.** Report only numbers from runs the team made on the frozen version, on a named machine, on a stated date. Each scenario result comes from a run by a named team member, by hand, on the production build. A number that was not measured is written "not measured".
- **5.1** Methods, algorithms, tools and techniques, with the trade-offs and the selection-criteria table the template requires.
- **5.2** Results and benchmarking: scenario pass rate, the isolation sweep, an exact count of denial tests, retrieval by method and language, answer support with two reviewers, speed on the server, the value test, usability, accessibility, reliability.
- **5.3** Test plan (IEEE structure) with 25 to 40 test cases and traceability to FR-01 to FR-22.
- **5.4** Test report: results by suite, scenario results, defects found and fixed (G05 is a good one to write up in full once fixed), known limits.
- The plan lists 15 tables, 10 figures, a 14-step "before Chapter 5 can be written" list and a 12-point checklist.

### 10.9 Other open items

- Rotating the hosted-model key that was printed in a log: confirm with the owner that it is done.
- Clean-up of the scenario copies, worktrees and test buckets. `git worktree list` in `C:\Projects\selah-fresh` shows 23 entries; most are finished work. Remove a copy's data with `SELAH_INSTANCE=<name> npm run reset:local`.
- `C:\Projects\selah-fresh` is 126 commits behind `main`, with two untracked items (`package-lock.json` at the root and a tool settings folder). Decide whether to pull.
- The scenario screenshots have no backup (section 2.7).
- The Arabic text on the Selah map needs a review by a native reader.
- Other folders seen under `C:\Projects\` that look like older copies: `selah` and `selah-backup-2026-10-24` (not git repositories), `selah-fix` (a worktree on `fix/assistant-test-date`, merged as #150), `scenc-work` (files made during scenarios 14 and 15). They were not checked in detail.

---

## 11. Next steps, in order

1. **Back up the screenshots.** Copy `C:\Projects\selah-scenario-shots\` somewhere safe; it is the only thing not backed up. (This document, the study guide and the recommendations are now in the repository.)
2. **Get every team member running it.** Clone, `npm run walkthrough -- --fresh`, sign in as three roles, follow `docs/walkthrough.md` section 5. Read `CLAUDE.md` and the team handbook.
3. **Tidy the report** for the open notes in 10.7 that the supervisor will notice (date, blank page, tone in 2.3.4, Figure 4.10).
4. **Fix G05**, with a test that fails first and an independent review (migration 0116). Then the other privacy items of the first batch: G01, G02, G03, G04, G70.
5. **Return a real 404** for "Not found" pages (G07).
6. **Finish the isolation sweep** (scenario 19) on every copy, run by someone who did not build the feature. Put the report in `docs/review/scenarios/`.
7. **Fix the one unit test** that reads the machine's setting (`masking-on.test.ts`) so the full suite passes everywhere.
8. **Handle the 13 open Dependabot pull requests**: run the full-stack check for the image updates; fix or close the failing ones.
9. **Work the rest of the first batch**: G14, then G31 to G34, the missing notices, G42, G40.
10. **Set up the real server or a staging server.** Run the end-to-end suite there after adapting the assistant tests to the local model.
11. **Measure on that server**: page times on a production build, assistant answer times, indexing time, memory. Take the answer time to the firm (question 18).
12. **Re-run the labelled test set**: all questions for each search method, a larger answer sample, two reviewers, its own database. Run the model comparisons for the selection table.
13. **Run the value test** with several testers.
14. **Re-run every scenario by hand** on the production build, including the failed steps (scenarios 1, 5, 9, 13, 15, 18, 20). Write the scenario report.
15. **Gate C**: the product owner decides whether to go on to the go-live list.
16. **Take the 34 open questions to the firm.** Start with the ones that block go-live: 18, 19, 20, 22, 28, 29, 30.
17. **Work the go-live list** (10.2) only if Gate C says yes: mail domain, backups and a restore drill, legal review, penetration test, the clean-up script, the migration steps, the direct way in.
18. **Freeze the version** and record the commit, the machines and the dates. Then **write Chapter 5** from the plan in `report/changes.md`, and Chapter 6.
19. **Planned features** (5.10) come after all of this, each only when it is shown to be needed. First in line: lanes (U6), the client's own report page (R7), save an answer as a note (I10).

**Working rules to keep** (from `CLAUDE.md` and `docs/handoff.md`): a branch and a pull request for every change; green CI and a code review before merge; an independent review for any privacy, permission, AI or database change; update `docs/system-map.md` and run `npm run map` in the same pull request when a connection changes; tick the item in `docs/progress-checklist.md`; Arabic first, plain words, labels from the two message files; no real data, no real names, no keys.
