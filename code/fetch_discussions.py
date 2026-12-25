"""
Fetch recent GitHub Discussions and Giscus comments for
amartirosyan55-crypto/casimir-research-journal so the daily research agent
can incorporate collaborator and community scientific feedback.
"""

import json
import shutil
import subprocess
import sys

QUERY = (
    "query($owner: String!, $name: String!) { "
    "repository(owner: $owner, name: $name) { "
    "discussions(first: 20, orderBy: {field: UPDATED_AT, direction: DESC}) { "
    "nodes { number title url updatedAt author { login } body "
    "comments(last: 20) { nodes { createdAt author { login } body } } } } } }"
)


def main():
    gh_bin = shutil.which("gh") or "gh"
    cmd = [
        gh_bin,
        "api",
        "graphql",
        "-F",
        "owner=amartirosyan55-crypto",
        "-F",
        "name=casimir-research-journal",
        "-f",
        f"query={QUERY}",
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        print(f"Error fetching discussions: {proc.stderr.strip()}", file=sys.stderr)
        sys.exit(proc.returncode)

    data = json.loads(proc.stdout)
    nodes = data["data"]["repository"]["discussions"]["nodes"]
    if not nodes:
        print("No GitHub Discussions comments yet.")
        return

    for d in nodes:
        author = (d.get("author") or {}).get("login", "unknown")
        print(f"### Discussion #{d['number']}: {d['title']} ({d['url']})")
        print(f"Updated: {d['updatedAt']} | Opened by: @{author}")
        body = (d.get("body") or "").strip()
        if body:
            print(f"> {body[:400]}")
        for c in d.get("comments", {}).get("nodes", []):
            c_author = (c.get("author") or {}).get("login", "unknown")
            c_body = (c.get("body") or "").strip()
            print(f"- [{c['createdAt']}] @{c_author}: {c_body}")
        print()


if __name__ == "__main__":
    main()
