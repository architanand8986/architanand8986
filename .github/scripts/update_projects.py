#!/usr/bin/env python3
"""
Auto-refresh the featured projects table in README.md.

Fetches public repos for architanand8986 via the GitHub API, filters to
original (non-fork, non-archived) repos, scores them by ML/AI keyword
relevance + stars, and regenerates the projects table between
<!-- AUTO-PROJECTS-START --> and <!-- AUTO-PROJECTS-END --> markers.

Run locally:  GITHUB_TOKEN=your_token python .github/scripts/update_projects.py
"""

import json
import os
import re
import sys
import urllib.request
import urllib.error

USERNAME = "architanand8986"
README_PATH = "README.md"
START_MARKER = "<!-- AUTO-PROJECTS-START -->"
END_MARKER = "<!-- AUTO-PROJECTS-END -->"

ML_KEYWORDS = [
    "ml", "ai", "llm", "rag", "neural", "cnn", "pytorch", "tensorflow",
    "transformers", "summarization", "automl", "diffusion", "generative",
    "computer vision", "streamlit", "langchain", "groq", "huggingface",
    "scikit", "sklearn", "keras", "jupyter", "notebook", "dataset",
    "prediction", "classification", "regression", "chatbot", "bot",
    "vector", "embedding", "fine-tun", "finetun", "lora", "peft",
]


def fetch_repos():
    """Fetch all public repos for the user."""
    url = f"https://api.github.com/users/{USERNAME}/repos?per_page=100&sort=updated&direction=desc"
    headers = {"User-Agent": "github-actions-readme-bot"}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"token {token}"

    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.load(resp)
    except urllib.error.HTTPError as e:
        print(f"Failed to fetch repos: {e.code} {e.reason}", file=sys.stderr)
        sys.exit(1)


def ml_score(repo):
    """Score a repo by ML keyword matches + star boost."""
    text = ((repo.get("description") or "") + " " + repo.get("name", "")).lower()
    score = sum(1 for kw in ML_KEYWORDS if kw in text)
    # Star boost, capped so relevance still matters
    score += min(repo.get("stargazers_count", 0), 10)
    return score


def badge_md(name: str, lang: str | None, stars: int) -> str:
    """Build badge HTML for a project card."""
    badges = (
        f'<img src="https://img.shields.io/github/stars/{USERNAME}/{name}?'
        f'style=flat-square&color=FBBF24" alt="Stars" />'
    )
    if lang:
        safe_lang = lang.replace("+", "%2B").replace("#", "%23")
        badges += (
            f' <img src="https://img.shields.io/badge/{safe_lang}-'
            f'featured?style=flat-square" alt="{lang}" />'
        )
    return badges


def generate_card(repo) -> str:
    name = repo["name"]
    html_url = repo["html_url"]
    desc = repo.get("description") or "No description available"
    lang = repo.get("language")
    stars = repo.get("stargazers_count", 0)

    short_desc = desc[:220] + ("…" if len(desc) > 220 else "")

    return (
        f"### 🚀 **{name}**\n"
        f"{badge_md(name, lang, stars)}\n\n"
        f"{short_desc}\n\n"
        f"🔗 [**View Repository**]({html_url})\n"
    )


def build_table(featured) -> str:
    """Build the 2-column HTML table body."""
    rows = []
    for i in range(0, len(featured), 2):
        pair = featured[i : i + 2]
        cells = []
        for repo in pair:
            cells.append(
                f'<td width="50%" valign="top">\n\n{generate_card(repo)}\n\n</td>'
            )
        if len(pair) == 1:
            cells.append('<td width="50%" valign="top">\n\n&nbsp;\n\n</td>')
        rows.append(f"<tr>\n" + "".join(cells) + "\n</tr>")
    return "\n".join(rows)


def main():
    with open(README_PATH, "r", encoding="utf-8") as f:
        content = f.read()

    if START_MARKER not in content or END_MARKER not in content:
        print("ERROR: Auto-project markers not found in README.md", file=sys.stderr)
        sys.exit(1)

    repos = fetch_repos()

    # Keep only original, non-archived repos
    original = [r for r in repos if not r.get("fork") and not r.get("archived")]
    original.sort(key=ml_score, reverse=True)
    featured = original[:8]

    table_body = build_table(featured)
    new_block = (
        f"{START_MARKER}\n\n<table>\n{table_body}\n</table>\n\n{END_MARKER}"
    )

    pattern = re.compile(
        re.escape(START_MARKER) + r".*" + re.escape(END_MARKER), re.DOTALL
    )
    new_content = pattern.sub(new_block, content)

    if new_content != content:
        with open(README_PATH, "w", encoding="utf-8") as f:
            f.write(new_content)
        print("README.md updated with refreshed projects table.")
    else:
        print("No changes needed — projects table is already current.")


if __name__ == "__main__":
    main()
