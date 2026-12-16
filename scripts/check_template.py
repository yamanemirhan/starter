"""Check workflow entry points and links in project records offline."""

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SKILL_LINKS = {
    "grill-spec": ("docs/workflow.md#plan", "docs/workflow.md#record"),
    "tech-stack": ("docs/tech-stack.md",),
}
FILES = (
    "README.md",
    "AGENTS.md",
    "CLAUDE.md",
    ".github/PULL_REQUEST_TEMPLATE.md",
    ".github/workflows/ci.yml",
    "docs/architecture.md",
    "docs/decisions/TEMPLATE.md",
    "docs/designs/TEMPLATE.md",
    "docs/roadmap.md",
    "docs/tasks/TEMPLATE.md",
    "docs/tech-stack.md",
    "docs/workflow.md",
)


def section_ids(path):
    text = path.read_text(encoding="utf-8")
    for title in re.findall(r"^#{1,6} +(.+)$", text, flags=re.M):
        yield re.sub(r"[^\w -]", "", title.strip().lower()).replace(" ", "-")


def check_links(path, text):
    # The starter uses inline links and simple ATX headings.
    prose = re.sub(r"^```.*?^```", "", text, flags=re.M | re.S)
    for href in re.findall(r"\]\(([^\s)]+)\)", prose):
        link = urlsplit(href)
        if link.scheme or link.netloc:
            continue
        target = (path.parent / unquote(link.path)).resolve() if link.path else path
        if (target != ROOT and ROOT not in target.parents) or not target.exists():
            yield f"broken local link to {href}"
        elif link.fragment and target.is_file() and target.suffix == ".md":
            if unquote(link.fragment) not in section_ids(target):
                yield f"missing section in {href}"


def check():
    records = {
        path.relative_to(ROOT).as_posix()
        for folder in ("designs", "decisions", "tasks")
        for path in (ROOT / "docs" / folder).glob("*.md")
    }
    skills = {
        f"{agent}/skills/{skill}/SKILL.md": links
        for agent in (".agents", ".claude")
        for skill, links in SKILL_LINKS.items()
    }
    for name in sorted(set(FILES) | records | set(skills)):
        path = ROOT / name
        text = path.read_text(encoding="utf-8") if path.is_file() else ""
        if not text.strip():
            yield f"{name} is missing or empty"
            continue
        if path.suffix != ".md":
            continue

        if name == "CLAUDE.md" and "@AGENTS.md" not in text.splitlines():
            yield "CLAUDE.md must import @AGENTS.md"
        for link in skills.get(name, ()):
            if f"](../../../{link})" not in text:
                yield f"{name} must link to {link}"

        for error in check_links(path, text):
            yield f"{name} has a {error}"


if __name__ == "__main__":
    errors = list(check())
    if errors:
        sys.exit("\n".join(errors))
    print("Workflow files and record links passed.")
