# Agent Workflow Starter

A stack-independent GitHub template for building features with a coding agent.
Agree on a short design, implement it in a separate Git worktree, then review one
pull request against its acceptance criteria.

## Start a project

1. On GitHub, select **Use this template → Create a new repository**. Clone your new repository and open its root in your agent.
2. Replace the **Project** section of [AGENTS.md](AGENTS.md) with the product goal and any stack constraints. Commit the setup before creating worktrees.
3. Try one of the prompts below. Both skills use the same [planning instructions](docs/workflow.md#plan). No plugin is required.

| Agent | First request |
| --- | --- |
| Codex | `$grill-spec Let users export their bookmarks as JSON.` |
| Claude Code | `/grill-spec Let users export their bookmarks as JSON.` |
| Other agents | `Read AGENTS.md. Plan a JSON bookmark export and wait for my approval.` |

The agent inspects the repository, asks about unresolved decisions and drafts a
[design](docs/designs/TEMPLATE.md) in chat. Request changes or approve it to start implementation.

> Approved. Implement this design in a separate worktree. Save the design with the change, run the checks and prepare a PR description.

Review the diff and test evidence before merging. Ask explicitly if you want the
agent to push and open the PR. For small, well-defined fixes, skip the design.

[Example design and worktree commands](docs/workflow.md) · [PR template](.github/PULL_REQUEST_TEMPLATE.md)

## Checks and limits

- **Git** — Worktrees require a committed base and share local services. Use a distinct branch and directory for each task.
- **CI** — [GitHub Actions](.github/workflows/ci.yml) checks template files and links on PRs and pushes to `main`. [Enable build, tests and lint](docs/workflow.md#configure-checks) with your first application change.
- **Review** — Approval is a working agreement. Configure required reviews and status checks in GitHub to enforce merge rules.

Run the template check with `python3 scripts/check_template.py` or `py scripts/check_template.py` on Windows. It uses only the Python standard library.

[MIT License](LICENSE)
