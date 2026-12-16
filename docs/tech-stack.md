# Technology stack report

Report the current checkout in chat. Stay read-only. Use local files without
running project code, installing dependencies or contacting external services.
Skip secrets, private environment files and generated dependency directories.

## Inspect

1. Identify the requested component or group results by application, service or workspace. Check entry points, imports, manifests, lockfiles, runtime pins, build files and deployment configuration.
2. Look for direct use or active configuration. Separate development and CI tools from the application. Exclude examples, unused declarations and transitive packages from confirmed use.
3. Compare the evidence with the [technology stack](architecture.md#technology-stack), approved designs and decisions. Flag unsupported claims and missing project choices. Inherited starter tooling needs no architecture entry.

## Return

Use the [project language](../AGENTS.md#preferences) unless the user specifies another.
Keep one row per significant technology.

| Technology | Version | Purpose | Rationale | Evidence |
| --- | --- | --- | --- | --- |

- Cite file paths. Label versions as locked, pinned or declared. Preserve ranges and show conflicts. Use `Unknown` when unavailable. Repository evidence alone cannot establish the deployed version.
- Use documented reasons only. Write `Undocumented` when the reason is absent.
- Separate approved plans from discrepancies. If no application exists, say so and list only verified tooling. Suggest corrections in chat. Keep version numbers in project files and out of the architecture table.
