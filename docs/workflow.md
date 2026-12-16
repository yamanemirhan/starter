# Feature workflow

## Plan

1. Stay read-only. Inspect the [project](../AGENTS.md), [roadmap](roadmap.md), [architecture](architecture.md), relevant code, tests and history. Reuse decisions already made.
2. Ask only about unresolved choices that change scope, risks or acceptance. Group up to four independent questions, recommend an answer for each and wait for replies.
3. For a new project or stack change, ask about unresolved technology preferences, requirements and hosting, database or infrastructure limits. Offer to choose the stack. If delegated, recommend one option and explain its main trade-off.
4. Draft a [short design](designs/TEMPLATE.md) in chat. Include proposed stack changes and assumptions. Ask for approval and revise as needed. On approval, continue to [Record](#record).

## Record

Approval triggers documentation, even when the user only says “Approved”.
An explicit read-only request takes precedence. In that case, return the record in chat and say it is unsaved.

1. In the task [worktree](#workspace), save or update `docs/designs/<slug>.md` with the approved scope and date before coding. Keep it as short as the [example](designs/EXAMPLE.md).
2. On first approval, fill in the project section of [AGENTS.md](../AGENTS.md). Record boundaries, interfaces and constraints in [architecture](architecture.md). Add approved [technology choices](architecture.md#technology-stack) with their purpose and rationale. Mark unimplemented choices as planned. Keep versions in project files.
3. Update the [roadmap](roadmap.md) with the design link, outcomes, owners, prerequisites and next action. Preserve agreed task IDs. For a parallel plan, prepare [handoffs](#handoff).
4. Check the records and commit only the approved documentation locally. Report the worktree path, branch, design and commit. If saving or committing is restricted, identify what remains local or unsaved.

Start coding only when requested. If scope changes, confirm the change and update the design first.

## Workspace

Use one worktree and branch per task. If the tool already assigned one, reuse it.
Otherwise, from the intended base commit, run each command only after the previous one succeeds.

```sh
git worktree add --no-track -b feat/export-bookmarks ../export-bookmarks HEAD
cd ../export-bookmarks
git status --short --branch
```

Confirm the directory, branch and base. Preserve unrelated edits. After merge, check for
local files worth keeping, including ignored files. From the primary checkout, remove
a clean worktree with `git worktree remove ../export-bookmarks`.

## Handoff

1. **Coordinate** — One owner maintains shared records, configuration and lockfiles. Agree on interfaces. Assign disjoint paths in `docs/tasks/<id>.md` using the [task template](tasks/TEMPLATE.md).
2. **Branch** — Start independent worktrees at the same commit containing the plan and verified prerequisites. Use separate ports and test databases.
3. **Work** — Each worker edits only assigned paths and their task file. Put progress, checks, blockers, proposed shared edits and the next action there.
4. **Integrate** — The coordinator applies shared updates, verifies the combined result and refreshes the roadmap before releasing dependent tasks.

For a transfer, stop the outgoing writer. Resume uncommitted work in its original
worktree. To switch worktrees, commit the task and handoff together, then start
a new branch from that commit. Verify the branch, files and checks before resuming.

## Implement

1. Reproduce bugs first. Implement one behavior at a time and verify each acceptance criterion with a test or a reproducible manual check.
2. Update affected usage, setup and contracts within your ownership. For a consequential trade-off, record [why](decisions/TEMPLATE.md) in `docs/decisions/<slug>.md`. Link it from the architecture and any decision it supersedes.
3. When adopting, replacing or removing technology, update the [stack table](architecture.md#technology-stack) in the same change. Mark use only when code or configuration supports it. Parallel workers hand shared edits to the coordinator.
4. Run [checks](#configure-checks). Diagnose failures, fix those in scope and rerun. Keep unresolved issues visible. Inspect the diff and untracked files.
5. Prepare a [PR description](../.github/PULL_REQUEST_TEMPLATE.md) with the design or expected fix, evidence and remaining risks. Record pending review separately from completed work.

## Review

Compare the diff, documentation and test evidence against the design or expected fix.
Report regressions, missing checks and stale records with file and line references.
Leave the checkout unchanged.

## Updates

Keep records short and current. Update the existing source once and link to it.
Use the roadmap for shared progress or the assigned task file for parallel work.
On pause, record the last check and the next action. Mark work done only with evidence.
For minor changes with no lasting impact, the PR or completion note is enough.

For a requested update, follow the [project preferences](../AGENTS.md#preferences).
Use three to five bullets. State the period and link to evidence.

- **Plan** — Goal, priorities and owners, relevant documentation, dependencies or decisions needed.
- **Status** — Verified outcomes, work in progress, blockers with owners, next action.

Use the agreed cadence if one exists. Prepare drafts in the current session.
Scheduled delivery requires separate automation and an authorized destination.

## Configure checks

On the first application change, replace the starter README with project instructions.
Record setup and test locations in [AGENTS.md](../AGENTS.md).

1. Add `scripts/verify.sh` with installation, build, test and lint commands. Run `bash -euo pipefail scripts/verify.sh` from the root. On Windows, use Git Bash.
2. In [ci.yml](../.github/workflows/ci.yml), configure the runtime, set `VERIFY_SCRIPT` to `"scripts/verify.sh"` and adjust `main` if needed.
3. Confirm **Build, test and lint** runs on the PR. Until enabled, CI checks only the template. A missing script fails CI once enabled.
