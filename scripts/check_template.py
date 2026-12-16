"""Check the starter's entry points and relative Markdown links offline."""

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
FILES = (
    "README.md",
    "AGENTS.md",
    "CLAUDE.md",
    ".agents/skills/grill-spec/SKILL.md",
    ".claude/skills/grill-spec/SKILL.md",
    ".github/PULL_REQUEST_TEMPLATE.md",
    ".github/workflows/ci.yml",
    "docs/workflow.md",
    "docs/designs/TEMPLATE.md",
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
    for name in FILES:
        path = ROOT / name
        text = path.read_text(encoding="utf-8") if path.is_file() else ""
        if not text.strip():
            yield f"{name} is missing or empty"
            continue
        if path.suffix != ".md":
            continue

        if name == "CLAUDE.md" and "@AGENTS.md" not in text.splitlines():
            yield "CLAUDE.md must import @AGENTS.md"
        if path.name == "SKILL.md" and "docs/workflow.md#plan" not in text:
            yield f"{name} must link to the shared planning instructions"

        for error in check_links(path, text):
            yield f"{name} has a {error}"


if __name__ == "__main__":
    errors = list(check())
    if errors:
        sys.exit("\n".join(errors))
    print("Template files and links passed.")
