"""Show the latest default-branch commits of public, non-fork projects."""

from datetime import datetime, timedelta, timezone
from html import escape
import json
from pathlib import Path
import re
import subprocess


def api(endpoint):
    return json.loads(subprocess.check_output(["gh", "api", endpoint]))


def projects():
    page = 1
    while True:
        repos = api(f"users/Hccfly/repos?type=owner&sort=pushed&per_page=100&page={page}")
        for repo in repos:
            if (repo["visibility"] == "public" and not repo["fork"]
                    and repo["name"].lower() != "hccfly"):
                yield repo
        if len(repos) < 100:
            break
        page += 1


def render(repos):
    stars = sum(repo["stargazers_count"] for repo in repos)
    python_count = sum(repo["language"] == "Python" for repo in repos)
    lines = [
        f"📦 **{len(repos)}** 个公开原创仓库　·　🐍 **{python_count}** 个以 Python 为主　·　⭐ **{stars}** 个 Star",
        "",
        "最近推送的项目 · 默认分支最新提交",
        "",
    ]
    recent = []
    for repo in repos:
        if not repo["size"] or repo["archived"]:
            continue
        commits = api(f"repos/{repo['full_name']}/commits?per_page=1")
        if not commits:
            continue
        item = commits[0]
        commit = item["commit"]
        date = datetime.fromisoformat(commit["committer"]["date"].replace("Z", "+00:00"))
        day = date.astimezone(timezone(timedelta(hours=8))).date()
        subject = commit["message"].partition("\n")[0].strip() or item["sha"][:7]
        subject = re.sub(r"^(fix|test|docs|feat|chore|refactor):\s*", "", subject)
        if len(subject) > 72:
            subject = subject[:71] + "…"
        # Keep untrusted commit titles out of Markdown and HTML syntax.
        subject = re.sub(r"([\\`*_{}\[\]()#!|~@])", r"\\\1", escape(subject, quote=False))
        recent.append(f"- `{day}` [{repo['name']}]({repo['html_url']}) · [{subject}]({item['html_url']})")
        if len(recent) == 3:
            break
    return "\n".join(lines + recent)


if __name__ == "__main__":
    path = Path(__file__).resolve().parents[1] / "README.md"
    original = path.read_text(encoding="utf-8")
    before, start, rest = original.partition("<!-- public-activity:start -->")
    _, end, after = rest.partition("<!-- public-activity:end -->")
    if not start or not end:
        raise ValueError("Missing activity markers")
    content = render(list(projects()))
    path.write_text(f"{before}{start}\n{content}\n{end}{after}", encoding="utf-8", newline="\n")
