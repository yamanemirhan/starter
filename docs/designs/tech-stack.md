# Technology stack report

**Approved on 2026-12-16**

- **Goal** — Let users see which technologies a project uses and why.
- **Scope** — Ask about unresolved stack choices, record approved decisions and inspect the current checkout on demand.
- **Approach** — Both agents follow one read-only procedure. Keep version numbers in project files.
- **Failures** — Show missing evidence and contradictions. Never infer a reason from a dependency name.

## Acceptance criteria

- [ ] Planning covers unresolved technology and hosting constraints without repeating settled questions.
- [ ] The architecture distinguishes planned technology from observed use and stays current as the project changes.
- [ ] Both commands report scope, versions, purpose, documented rationale and discrepancies without editing files.
