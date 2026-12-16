# Working agreements

## Project

This starter provides a [feature workflow](docs/workflow.md). On first approval,
replace this paragraph with the project goal, constraints and a short code map.
Add setup and test locations as they become known.

## Preferences

Write project records and reports in English by default. Use the requested
language, audience and format for the specified scope. Save ongoing project
preferences here. Keep one-off requests local to that output.

## Start here

For questions about the project's technologies or versions, return a [read-only stack report](docs/tech-stack.md).

1. Check the branch and local edits. Read the [roadmap](docs/roadmap.md), relevant design and task handoff. If an existing task is missing, check `git worktree list` and local branches before asking for context.
2. For new or unclear behavior, [plan](docs/workflow.md#plan) in chat. **On approval, [record](docs/workflow.md#record) the decisions immediately**, even if coding starts later. Respect explicit read-only requests.
3. When asked to build, [implement](docs/workflow.md#implement) the approved scope. For a small, clear fix, state the expected result and skip the design.
4. For parallel work or a change of agent, follow [Handoff](docs/workflow.md#handoff). For review only, [report findings](docs/workflow.md#review) without editing.

## Before stopping

- On every change or pause, [update the records](docs/workflow.md#updates) without waiting for a reminder. Summarize the outcome, evidence and next step. Keep read-only tasks in chat.
- After edits, run `python3 scripts/check_template.py` (`py scripts/check_template.py` on Windows) and applicable [project checks](docs/workflow.md#configure-checks). Report any gaps.
- Keep secrets, unnecessary personal data and chat transcripts out of records. Push, open a PR or send a report only when authorized.
