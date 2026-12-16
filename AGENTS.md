# Working agreements

## Project

This repository provides a development workflow for new projects. It has no
application code yet. The workflow lives in [docs/workflow.md](docs/workflow.md).

## Choose the path

- **Feature, ambiguous request or change to a public contract** — Follow [Plan](docs/workflow.md#plan). Wait for the user's approval before editing.
- **Approved design** — Start at [Implement](docs/workflow.md#implement). Revisit the design if the scope or observable behavior changes.
- **Small, well-defined fix** — State the expected result and go straight to [Implement](docs/workflow.md#implement).
- **Review request** — Follow [Review](docs/workflow.md#review) and report findings without editing.

## Verification

Run `python3 scripts/check_template.py` after workflow changes (`py scripts/check_template.py` on Windows).
With the first application change, [configure project checks](docs/workflow.md#configure-checks).
For application changes, run the verification script configured in [CI](.github/workflows/ci.yml).
Report the exact commands and results, including anything blocked or unconfigured.
Keep credentials out of files, logs and review notes.
