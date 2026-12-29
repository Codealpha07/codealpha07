"""Keep the open-source section of README.md up to date.

Runs daily from .github/workflows/open-source.yml. It finds every pull request
the user has opened in other people's repositories and:

1. Rewrites the table between <!-- OSS:START --> and <!-- OSS:END -->.
2. Updates each status marker in the hand-written highlights, written as
   <!-- status:owner/repo#123 -->Open<!-- /status -->.

Only the Python standard library is used.
"""

import json
import os
import re
import urllib.request

USER = "Codealpha07"
README = "README.md"

# Owners to leave out: your own account, team and hackathon repos, and your
# employer (work PRs belong on the resume, not in this list). The search above
# also only looks at public repositories, so private work never shows here.
EXCLUDE_OWNERS = {"codealpha07", "ctrlalt07", "sneharathod7", "advaitmulmule", "koinx-tech"}

# Individual pull requests to leave out, for example small typo fixes.
EXCLUDE_PRS = {"nothings/stb#1801", "nothings/stb#1802", "nothings/stb#1803"}

# Friendly project names. Anything not listed shows its repository name.
NAMES = {
    "ML4EP/SOFIE": "SOFIE (CERN)",
    "root-project/root": "ROOT (CERN)",
    "vgvassilev/clad": "clad",
    "gofr-dev/gofr": "GoFr",
    "tensorflow/tensorflow": "TensorFlow",
}


def api(url):
    req = urllib.request.Request(url, headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": f"{USER}-readme-bot",
        **({"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"}
           if os.environ.get("GITHUB_TOKEN") else {}),
    })
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def fetch_prs():
    items, page = [], 1
    while True:
        data = api("https://api.github.com/search/issues"
                   f"?q=author:{USER}+type:pr+is:public&per_page=100&page={page}")
        items += data.get("items", [])
        if len(items) >= data.get("total_count", 0) or not data.get("items"):
            return items
        page += 1


def status_of(item):
    if item["pull_request"].get("merged_at"):
        return "Merged"
    if item["state"] == "closed":
        return "Closed"
    return "Draft" if item.get("draft") else "Open"


def main():
    prs = []
    for item in fetch_prs():
        repo = item["repository_url"].split("/repos/", 1)[1]
        key = f"{repo}#{item['number']}"
        prs.append({
            "repo": repo,
            "key": key,
            "number": item["number"],
            "title": item["title"].replace("|", "\\|"),
            "url": item["html_url"],
            "status": status_of(item),
            "date": (item["pull_request"].get("merged_at") or item["created_at"])[:10],
        })

    # Upstream work only: skip own and team repos, excluded PRs, and PRs
    # that were closed without being merged.
    upstream = [p for p in prs
                if p["repo"].split("/")[0].lower() not in EXCLUDE_OWNERS
                and p["key"] not in EXCLUDE_PRS
                and p["status"] != "Closed"]
    upstream.sort(key=lambda p: p["date"], reverse=True)

    merged = sum(p["status"] == "Merged" for p in upstream)
    projects = len({p["repo"] for p in upstream})
    summary = (f"{len(upstream)} pull {'request' if len(upstream) == 1 else 'requests'} "
               f"to {projects} {'project' if projects == 1 else 'projects'}"
               + (f", {merged} merged." if merged else "."))

    rows = ["| Project | Pull request | Status | Date |", "|---|---|---|---|"]
    for p in upstream:
        name = NAMES.get(p["repo"], p["repo"].split("/")[1])
        rows.append(f"| {name} | [#{p['number']}]({p['url']}) {p['title']} "
                    f"| {p['status']} | {p['date']} |")
    block = ("<!-- OSS:START -->\n"
             "<!-- Updated daily by .github/workflows/open-source.yml. Do not edit by hand. -->\n"
             f"{summary}\n\n" + "\n".join(rows) + "\n<!-- OSS:END -->")

    with open(README, encoding="utf-8") as f:
        text = f.read()
    text = re.sub(r"<!-- OSS:START -->.*?<!-- OSS:END -->", lambda _: block,
                  text, flags=re.S)

    # Refresh the status markers in the hand-written highlights.
    by_key = {p["key"].lower(): p["status"] for p in prs}
    text = re.sub(
        r"(<!-- status:([^ ]+) -->)(.*?)(<!-- /status -->)",
        lambda m: m.group(1) + by_key.get(m.group(2).lower(), m.group(3)) + m.group(4),
        text)

    with open(README, "w", encoding="utf-8") as f:
        f.write(text)
    print(summary)


if __name__ == "__main__":
    main()
