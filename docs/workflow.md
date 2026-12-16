# Feature workflow

Each feature gets one approved design, one worktree and one focused pull request.
Small fixes with an obvious expected result can start at [Implement](#implement).

## Plan

1. Stay read-only. Inspect [project context](../AGENTS.md), relevant code, tests, public interfaces and recent changes. Identify what exists and what the request would change.
2. Ask only about decisions the repository cannot resolve. Group up to four independent questions about scope, failure behavior or acceptance. Recommend an answer for each and wait for the user's response.
3. Draft about 15 lines in chat using the [design template](designs/TEMPLATE.md). Include a successful case and a boundary or failure case that someone can reproduce. Label assumptions.
4. Ask the user to approve or revise the draft. If they request changes, update it in chat and ask again. Stop here until they approve.

### Example design

> **Export bookmarks as JSON**
>
> - **Goal** — A signed-in user can download their bookmarks for offline use.
> - **Scope** — Export the full collection. Import and filters are out of scope.
> - **Approach** — Add an Export button to the bookmarks page and reuse the owner's list query.
> - **Rules** — Write only titles and URLs in creation order. An empty list produces `[]`.
> - **Failures** — If the query fails, show a retry action and create no file.
>
> **Acceptance criteria**
>
> - [ ] When Alice and Bob have one bookmark each, Alice's file contains only her bookmark.
> - [ ] A failed query followed by a successful retry produces exactly one file.

## Implement

Use an assigned task worktree if one exists. Otherwise, start in the primary
checkout at the intended base commit. Run each command only if the previous one succeeded.

```sh
git worktree add --no-track -b feat/export-bookmarks ../export-bookmarks HEAD
cd ../export-bookmarks
git status --short --branch
```

`HEAD` includes local commits and excludes uncommitted changes. To start from the
remote default branch instead, fetch it and use its name, such as `origin/main`.
Give parallel tasks distinct branches, directories, ports and test databases.

1. Confirm the directory, branch and base. Leave unrelated edits intact. If there is an approved design, save it as `docs/designs/<slug>.md` in this worktree before coding.
2. Implement one end-to-end behavior at a time. Add a test for each acceptance criterion, or document a manual check where automation is impractical. For a bug, reproduce it first.
3. Run the [project checks](../AGENTS.md#verification). Diagnose failures, fix those in scope and rerun. Report persistent failures with evidence. Keep checks enabled.
4. Inspect the complete diff and untracked files. Prepare a [PR description](../.github/PULL_REQUEST_TEMPLATE.md). Link the design on the feature branch or state the expected result for a small fix. Push and open a PR only when requested.

## Review

Compare the diff, tests and CI results with each acceptance criterion or expected fix.
Report missing cases, unrelated changes and regressions with file and line references.
Leave the checkout unchanged.

## Finish

The author fixes CI failures, reruns checks and requests human review. After merge,
check for uncommitted changes and local files worth keeping, including ignored files.
For a clean worktree, run `git worktree remove ../export-bookmarks` from the primary checkout.

## Configure checks

The starter includes no application runtime or test suite. A green run initially
covers only the template. With the first application change, complete these steps.

1. Record the source and test locations and setup command in [AGENTS.md](../AGENTS.md). Replace the starter README with project instructions.
2. Add `scripts/verify.sh` with your dependency installation, build, test and lint commands. Run `bash -euo pipefail scripts/verify.sh` from the repository root. On Windows, use Git Bash.
3. In [ci.yml](../.github/workflows/ci.yml), add any runtime setup before **Build, test and lint**. Set `VERIFY_SCRIPT` to `"scripts/verify.sh"` and adjust `main` if your default branch differs.
4. Confirm the step runs on the pull request. Once enabled, a missing script fails CI.
