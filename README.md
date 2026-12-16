# Agent Workflow Starter

A GitHub template for building software with Codex, Claude Code or any agent
that can read Markdown. Keep decisions in the repository so the next session
can pick up the work without the original chat.

## Start a project

1. Select **Use this template → Create a new repository**. Clone the new repository and open its root in your agent.
2. Describe the outcome you want. The agent inspects the project and drafts a [short design](docs/designs/TEMPLATE.md) in chat.
3. Say **Approved** to save the plan in a local commit on a task branch. Say **Approved. Start implementation.** to continue into code.

| Agent | Example request |
| --- | --- |
| Codex | `$grill-spec Let users export bookmarks as JSON.` |
| Claude Code | `/grill-spec Let users export bookmarks as JSON.` |
| Other | `Read AGENTS.md and plan a JSON bookmark export.` |

For a small, well-defined fix, go straight to the expected result. No plugin is required.

## What the agent maintains

| Record | When it changes |
| --- | --- |
| [Project context](AGENTS.md) and [architecture](docs/architecture.md) | First approval, setup or interface changes |
| [Designs](docs/designs/EXAMPLE.md) and [decisions](docs/decisions/TEMPLATE.md) | Approved scope or significant trade-offs |
| [Roadmap](docs/roadmap.md) and [handoffs](docs/workflow.md#handoff) | Work starts, pauses, changes hands or finishes |

To resume, open the worktree the agent reported. For parallel work, start each agent
on its own branch from the shared plan commit.

Records and [updates](docs/workflow.md#updates) default to English. You can set a
project preference or ask for a one-time exception, such as `Summarize progress in Turkish in three bullets.`

## Checks and limits

Run `python3 scripts/check_template.py` or `py scripts/check_template.py` on Windows.
[CI](.github/workflows/ci.yml) checks the template on PRs and pushes to `main`.
[Enable application checks](docs/workflow.md#configure-checks) with the first code change.

Agents follow [repository instructions](AGENTS.md) during active sessions.
Configure required reviews in GitHub and authorize any external delivery separately.

[Full workflow](docs/workflow.md) · [PR template](.github/PULL_REQUEST_TEMPLATE.md) · [MIT License](LICENSE)
