"""
Open a GitHub Discussion in amartirosyan55-crypto/casimir-research-journal (General category),
used by the Sunday 7:00 AM PT Weekly Planning automation so collaborators can review,
comment on, or approve the proposed weekly plan from anywhere.

Usage:
    python code/open_discussion.py --title "Weekly Plan — 2026-W53 [Proposed]" --body-file weekly/2026-W53-plan.md
    python code/open_discussion.py --title "..." --body-file ... --dry-run
"""

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

REPO_ID = "R_kgDOWg8u5g"
CATEGORY_ID = "DIC_kwDOWg8u5s4DOUVN"  # General

MUTATION = (
    "mutation($repoId: ID!, $categoryId: ID!, $title: String!, $body: String!) { "
    "createDiscussion(input: {repositoryId: $repoId, categoryId: $categoryId, title: $title, body: $body}) { "
    "discussion { number title url } } }"
)


def strip_frontmatter(text: str) -> str:
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) == 3:
            return parts[2].strip()
    return text.strip()


def main():
    parser = argparse.ArgumentParser(description="Create a GitHub Discussion for weekly planning.")
    parser.add_argument("--title", required=True, help="Discussion title")
    parser.add_argument("--body-file", required=True, help="Markdown file whose contents form the discussion body")
    parser.add_argument("--dry-run", action="store_true", help="Validate inputs without calling GitHub API")
    args = parser.parse_args()

    body_path = Path(args.body_file)
    if not body_path.exists():
        print(f"Error: body file not found: {body_path}", file=sys.stderr)
        sys.exit(1)

    body = strip_frontmatter(body_path.read_text(encoding="utf-8"))
    footer = (
        "\n\n---\n"
        "*Reply directly in this thread before Sunday 6:00 PM PT to approve, reorder, or adjust tasks. "
        "If no changes are posted, the proposed fallback plan activates automatically.*"
    )
    full_body = body + footer

    if args.dry_run:
        print(f"[DRY RUN] Would create discussion: {args.title} ({len(full_body)} chars)")
        return

    gh_bin = shutil.which("gh") or "gh"
    payload = json.dumps({
        "query": MUTATION,
        "variables": {
            "repoId": REPO_ID,
            "categoryId": CATEGORY_ID,
            "title": args.title,
            "body": full_body,
        },
    })
    proc = subprocess.run(
        [gh_bin, "api", "graphql", "--input", "-"],
        input=payload,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    if proc.returncode != 0:
        print(f"Error creating discussion: {proc.stderr.strip()}", file=sys.stderr)
        sys.exit(proc.returncode)

    result = json.loads(proc.stdout)
    if "errors" in result:
        print(f"GraphQL errors: {result['errors']}", file=sys.stderr)
        sys.exit(1)

    disc = result["data"]["createDiscussion"]["discussion"]
    print(f"Created Discussion #{disc['number']}: {disc['title']} -> {disc['url']}")


if __name__ == "__main__":
    main()
