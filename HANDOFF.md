# Project handoff

- format: cross-agent-handoff/1
- task_status: in_progress
- handoff: ready
- writer: none
- updated_at: 2027-01-01T08:18:45+07:00

## Project
Cross-Agent Handoff: portable sequential project continuity and a Claude Code plugin wrapper.
Public source: https://github.com/kristianrolando/cross-agent-handoff
Rules: AGENTS.md. Contributor workflow: CONTRIBUTING.md. Claude adapter: CLAUDE.md.
User docs: README.md. Design: docs/architecture.md. Evidence: docs/validation.md.
Host loading/routing: skills/cross-agent-handoff/references/agents.md.
Release history: docs/releasing.md. Roadmap: docs/roadmap/.

## Task
Latest (2027-01-01): maintainer approved fixing the PR #9 review finding, rerunning the trial and merging PR #9 (done). No release, tag or force push.
Earlier 2026-12-31: evaluation of real use across the maintainer's projects (PR #9; public files carry no project names, private paths or log quotes); review of PR #7 and #8; PR #6 merged.
Maintain the skill. Checkpoint format is unchanged. Talk to the maintainer in Indonesian; write code and docs in English.

## State
PR #9 merged 2027-01-01 on approval (merge 8c3cc71, 18/18 on head f2b127b, main 9/9 run 53067621142); branch feat/real-use-findings kept. Not released (CHANGELOG "Unreleased"); no tag.
PR #10 from a contributor fork (lock history after an unterminated append; lock.py, lock.md, test_lock.py): opened 2026-12-31. Reviewed locally 2027-01-01 (head d970d90), nothing posted: fix is sound; one new test fails on macOS (18 lock tests, 1 fail, merged with main) because self.root is unresolved; `.resolve()` in setUp makes all pass. Suggest changes plus a CHANGELOG line. Windows not run; hosted CI awaits maintainer approval.
PR #9 contents: helper warns about adapted checkpoints instead of rejecting them (tests first), new routing block (159 of <160 words) in AGENTS.md and references/setup.md, evidence in docs/evidence/real-use-2026-12-31.md. SKILL.md unchanged. Private report (never publish): laporan.md in the sibling folder cross-agent-handoff-eval.
Git decoding fix: PR #6 (166b777), unreleased. Known limit: macOS NFD names are reported as changed.
Raw logs of Experiments A and B: not found; scores and kit remain.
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
- 2026-12-31, this branch: 119 tests OK on Python 3.9.6 and 3.15.2 (one Linux-only skip), `git diff --check` clean, `claude plugin validate .` passed. Block trial on Codex: stops for another active writer 8/8 (old 0/8), valid status 6/6 (old 1/6). Claude Code 4/4 against 0/4 on both. No difference on Antigravity. Then a Codex review P2 was accepted: writer check restored in the block, Codex rerun (S2 1/6, rest unchanged); Claude Code rerun 2027-01-01 after a new login: W 4/4, S 4/4 (first attempt void, expired login).
- Earlier test runs of PR #6, #7 and #8: docs/validation.md.
- 2026-12-04/05 release and trial checks: docs/validation.md.
- Live: Claude Code 2.1.318 ran the SessionStart and Stop hooks and the model quoted the
  injected context. StopFailure, PreCompact, guard, Codex and Antigravity hooks not run live.
- CI lessons: Ubuntu 3.9 needs the pinned ubuntu-24.04 runner; on Windows NUL stdin reports
  isatty, so hooks.py treats EOF as no confirmation.
- Hook facts: official pages fetched 2026-11-08, links in docs/roadmap/v0.2.0-audit.md.

## Next
PR #7 and #8 now conflict with main (PR #9 changed AGENTS.md and setup.md): the contributor resolves them; keep the tested routing block or test it again. Wait for them and review new commits as untrusted before any run. This update is committed on local branch docs/record-pr9-merge, not pushed: include it in the next PR. The maintainer decides what to post on PR #10. Also open: the blocked-probe plan and its quota (if adopted, put it in the block: the skill was loaded in 4 of 56 sessions), the block in their other projects, a release. Never move the v0.1.0 to v0.3.2 tags (one exception: docs/releasing.md).

## Recent outcomes
- 2027-01-01, Claude Code: fixed the PR #9 review finding, reran the block trial, merged PR #9 on approval.
- 2026-12-31, Claude Code with Codex and Antigravity as checkers: evaluated real use, changed the helper and the routing block.
- 2026-12-31, Claude Code: reconciled open work, reviewed PR #7 and #8 and requested changes, merged PR #6 on approval.
- 2026-12-08, Claude Code: merged PR #4 and PR #5 on request, recorded the missing raw logs, wrote two plans, fixed the Git decoding bug on a branch.
