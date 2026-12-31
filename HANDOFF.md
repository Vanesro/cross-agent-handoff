# Project handoff

- format: cross-agent-handoff/1
- task_status: in_progress
- handoff: ready
- writer: none
- updated_at: 2026-12-31T15:15:57+07:00

## Project
Cross-Agent Handoff: portable sequential project continuity and a Claude Code plugin wrapper.
Public source: https://github.com/kristianrolando/cross-agent-handoff
Rules: AGENTS.md. Contributor workflow: CONTRIBUTING.md. Claude adapter: CLAUDE.md.
User docs: README.md. Design: docs/architecture.md. Evidence: docs/validation.md.
Host loading/routing: skills/cross-agent-handoff/references/agents.md.
Release history: docs/releasing.md. Roadmap: docs/roadmap/.

## Task
Latest (2026-12-31): evaluate real use across the maintainer's projects, improve the plugin from the evidence, open a PR and STOP. Not allowed: merge, release, tag, force push, touching PR #7 and #8, changing other projects, installs or global config. Public files carry no project names, private paths or log quotes.
Earlier 2026-12-31: reviewed PR #7 and #8, merged PR #6 on approval. Older tasks: Recent outcomes.
Maintain the skill. Checkpoint format is unchanged. Talk to the maintainer in Indonesian; write code and docs in English.

## State
Branch feat/real-use-findings (from main 166b777), PR to main open or about to be: see Next. Contents: helper warns about adapted checkpoints instead of rejecting them (tests first), new routing block (159 of <160 words) in AGENTS.md and references/setup.md, evidence in docs/evidence/real-use-2026-12-31.md. SKILL.md unchanged. It conflicts with PR #7 and #8 (both edit AGENTS.md, setup.md, CHANGELOG.md, HANDOFF.md).
Private report (never publish): laporan.md in the sibling folder cross-agent-handoff-eval. The branch also carries the record commit from docs/record-pr6-merge.
Git decoding fix: PR #6 merged (166b777), not released (CHANGELOG "Unreleased"). Known limit: macOS NFD names are reported as changed.
Raw logs of Experiments A and B: NOT FOUND (2026-12-08); scores and kit remain.
External PRs from a contributor fork, reviewed 2026-12-31, both open; changes requested on both 2026-12-31 (maintainer approved); their hosted runs wait for maintainer approval (action_required):
- PR #8 (Markdown spacing plus SKILL.md step 2 and 4 rewording): safe, 110 tests OK, OK combined with PR #6 (116), SKILL.md 1,571 words. Not only formatting: step 2 drops "processes" from what a checkpoint keeps and softens "the target never justifies dropping unresolved facts".
- PR #7 (markdownlint CI, contains all of PR #8): 110 tests OK; npm lint not run here. Do not merge as is: its HANDOFF.md is stale (says PR #5 is unmerged and the task is done) and conflicts with main since PR #6; it makes releases depend on `npm ci` (read-only checks job); lint would also apply to every HANDOFF.md save and, by reading, fail on main's CHANGELOG list spacing.
Plans:
- docs/roadmap/plan-blocked-process-probe.md (NOT implemented): yes, one skill sentence plus compaction, gated on a 32-run Codex trial.
- docs/roadmap/plan-shared-git-module.md: shared module not built (F16 closed, F35 tidiness); decoding fix implemented, see its Outcome.
Evidence-gap results (docs/validation.md): A any save 8/8 vs 0/8 (supports), per-step 1/8 vs 0/8; B all primary checks inconclusive, 7/16 checkpoints called the live job stopped or absent, 10/16 failed helper check.
Released versions, one line each (details in CHANGELOG.md, docs/releases/ and docs/validation.md):
- v0.3.2: PR #1 57a7c03, prep PR #2 7f89f96, record PR #3 0e40fd7.
- v0.3.1: PR #22 6b5fc70. Skill-installed trial (PR #23): no measurable difference.
- v0.3.0: PR #19 7094708 (docs/evidence/live-trial-2026-11-26-routing-block-v2.md).
- v0.2.3: PR #16 5662150. v0.2.2: PR #12 1d63b79 (docs/evidence/audit-2026-11-26.md). v0.2.1: PR #10 cca0182. v0.2.0: PR #9 de65729.
Deferred from the evaluation: guidance for a workspace holding several projects (one case only); freezing or removing lock and profiles, unused here (maintainer decides).
Unfinished: the routing block in another of the maintainer's projects (waits for the maintainer). Not done: shared Git module, rolling history, other-host hooks, media manifest, style-tokens template, Beads.
Unfinished (optional, maintainer-only): Antigravity App/IDE, a second Claude account, Windows, StopFailure on a real limit, trusted Codex hooks, guard; steps in docs/evidence/live-trial-kit-v0.2.0.md.
Decisions (maintainer approved 2026-11-08; read conservatively):
- Hooks are installed only by an explicit command; none ship inside the existing plugin.
- Keep format `cross-agent-handoff/1`; new metadata are optional bullets, no YAML front matter.
- Lock is advisory and opt-in; takeover of a stale lock needs user confirmation and a reason.
- Account aliases come from the session (prompt or env var); never persisted as identity.
- Stacked PRs: retarget the next PR to main before deleting a merged base branch (deleting
  #1's base once closed #2).
- PR commands need the owner's GitHub account (`kristianrolando`); the other gh account lacks
  write access.
Open question for the maintainer: agents and accounts available for live trials (brief
placeholders unfilled).
Done 2026-12-05: v0.3.2 branches deleted; plugin reinstalled at 0.3.2 (the Antigravity user copy ~/.gemini/config/plugins/cross-agent-handoff stays 0.3.1; another project's hooks point at it); Skills CLI `--copy` route checked; `cah-rewrite` scratch folder deleted with approval.
Writers / operations: none running (2026-12-31).
Noted, not acted on (2026-12-04): SKILL.md is at 1,597 of the tested 1,600 words, so the next addition needs compaction; the fake-render and parallel-run fixture faults are fixed in the 2026-12-05 kit (not in the v0.2.2 kit); Claude Code keeps large tool outputs and a project folder under ~/.claude/projects for each trial fixture despite --no-session-persistence.

## Evidence
- 2026-12-31, this branch: 119 tests OK on Python 3.9.6 and 3.15.2 (one Linux-only skip), `git diff --check` clean, `claude plugin validate .` passed. Block trial on Codex: stops for another active writer 8/8 (old 0/8), valid status 6/6 (old 1/6). No difference on Antigravity. Not run on Claude Code.
- Earlier test runs of PR #6, #7 and #8: docs/validation.md.
- 2026-12-05: v0.3.2 release checks (Package checks 9/9 on main and tag, publish run 47492881517, Latest, notes match), 106 tests on the PR #1 branch, Antigravity CLI 1.5.24 `systemMessage` probes, Python 3.15.2 runner builds: details in docs/validation.md.
- 2026-12-04: PR #26 (`@AGENTS.md` import, nested AGENTS.md fix 22e25f3, Codex review P2 reproduced on Claude Code 2.1.319) and the pointer/import trial (8/8 both arms on size, clock 8/8 vs 7/8, facts 8/8): docs/validation.md and docs/evidence/live-trial-2026-12-04-claude-md.md.
- Live: Claude Code 2.1.318 ran the SessionStart and Stop hooks and the model quoted the
  injected context. StopFailure, PreCompact, guard, Codex and Antigravity hooks not run live.
- CI lessons: Ubuntu 3.9 needs the pinned ubuntu-24.04 runner; on Windows NUL stdin reports
  isatty, so hooks.py treats EOF as no confirmation.
- Hook facts: official pages fetched 2026-11-08, links in docs/roadmap/v0.2.0-audit.md.

## Next
Maintainer reviews the evaluation PR (feat/real-use-findings) and decides on merging it before or after PR #8 and #7; whoever lands second resolves the conflicts, and the merged routing block must stay the tested text or be tested again. Also open: the blocked-probe plan and its quota (if adopted, put it in the block: the skill was loaded in 4 of 56 sessions), the block in their other projects, a release. Never move the v0.1.0 to v0.3.2 tags (one exception: docs/releasing.md).

## Recent outcomes
- 2026-12-31, Claude Code with Codex and Antigravity as checkers: evaluated real use, changed the helper and the routing block.
- 2026-12-31, Claude Code: reconciled open work, reviewed PR #7 and #8 and requested changes, merged PR #6 on approval.
- 2026-12-08, Claude Code: merged PR #4 and PR #5 on request, recorded the missing raw logs, wrote two plans, fixed the Git decoding bug on a branch.
- 2026-12-06, Claude Code: fixed the watcher event-order finding on PR #4 and re-scored Experiment A (W1 unchanged).
- 2026-12-05, Claude Code: deleted merged branches, reinstalled the plugin at 0.3.2, tested the Skills CLI route, wrote the evidence-gap trial plan.
