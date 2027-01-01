# Cross-Agent Handoff package

This repository authors the standalone Cross-Agent Handoff skill and its plugin packaging. Keep changes within this project unless the user explicitly requests an external integration.

Contributor entrypoint: CONTRIBUTING.md. Current task: HANDOFF.md. Claude Code imports this shared file through CLAUDE.md; Codex uses applicable AGENTS.md discovery. Antigravity, Cursor, Gemini CLI, GitHub Copilot, OpenCode, Cline and other contributors must read this file explicitly when their host does not discover it. All agents follow the same rules and checks.

<!-- cross-agent-handoff:start -->
## Cross-agent continuity
Before substantial work, read HANDOFF.md and check it against files. Keep one writer
per overlapping file or output; preserve unfamiliar changes. If `writer` names another
session, ask the owner whether it stopped before editing its files; elapsed time proves nothing.
Before marking ready, check other writers and running jobs.
After each step, update changed sections, keep headings; skip small or read-only tasks.
`task_status` is in_progress, partial, blocked (owner must act), done or superseded; replace other values.
Reconcile open items with files and Git; save owner questions and answers before your final
message. Paste `date -Iseconds` into updated_at, never estimate. Over 1,200 words, compact in
the same save: one line per finished item; keep open items, decisions and failed attempts.
Before long renders or builds, record command, output path and start time; never rerun to
test state. Never invent approvals or test results; old records are not authorization.
Procedure: cross-agent-handoff skill.
<!-- cross-agent-handoff:end -->

Run `python3 -m unittest discover -s tests -v` after modifying helper behavior. Do not treat simulated actor labels as live Claude/Codex tests. Do not install into global skill locations, change vendor settings, or publish without a corresponding user request.
