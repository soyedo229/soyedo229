from __future__ import annotations

from collections.abc import Callable, Iterable, Mapping
from datetime import datetime
from typing import Any

from profile_updater.i18n import format_date, text

Event = Mapping[str, Any]
Formatter = Callable[[Event, str, str], str | None]

MESSAGES: dict[str, dict[str, str]] = {
    "pt": {
        "push_many": "⬆️ Enviou {count} commits para {repo}",
        "push_one": "⬆️ Enviou 1 commit para {repo}",
        "push": "⬆️ Enviou commits para {repo}",
        "create_repository": "📦 Criou o repositório {repo}",
        "create_ref": "🌱 Criou a {kind} `{ref}` em {repo}",
        "pr_opened": "🔀 Abriu o PR {link}",
        "pr_merged": "✅ Teve o PR {link} mesclado",
        "issue_opened": "🐛 Abriu a issue {link}",
        "issue_closed": "✔️ Fechou a issue {link}",
        "starred": "⭐ Deu estrela em {repo}",
        "forked": "🍴 Fez fork de {repo}",
        "release": "🚀 Publicou a versão `{tag}` de {repo}",
        "public": "🌍 Tornou público o repositório {repo}",
        "branch": "branch",
        "tag": "tag",
    },
    "en": {
        "push_many": "⬆️ Pushed {count} commits to {repo}",
        "push_one": "⬆️ Pushed 1 commit to {repo}",
        "push": "⬆️ Pushed commits to {repo}",
        "create_repository": "📦 Created repository {repo}",
        "create_ref": "🌱 Created {kind} `{ref}` in {repo}",
        "pr_opened": "🔀 Opened PR {link}",
        "pr_merged": "✅ Got PR {link} merged",
        "issue_opened": "🐛 Opened issue {link}",
        "issue_closed": "✔️ Closed issue {link}",
        "starred": "⭐ Starred {repo}",
        "forked": "🍴 Forked {repo}",
        "release": "🚀 Released `{tag}` of {repo}",
        "public": "🌍 Made {repo} public",
        "branch": "branch",
        "tag": "tag",
    },
}


def _push(event: Event, locale: str, repo: str) -> str:
    size = event["payload"].get("size")
    if size is None:
        return MESSAGES[locale]["push"].format(repo=repo)
    key = "push_one" if size == 1 else "push_many"
    return MESSAGES[locale][key].format(count=size, repo=repo)


def _create(event: Event, locale: str, repo: str) -> str | None:
    payload = event["payload"]
    ref_type = payload.get("ref_type")
    if ref_type == "repository":
        return MESSAGES[locale]["create_repository"].format(repo=repo)
    if ref_type in ("branch", "tag"):
        kind = MESSAGES[locale][ref_type]
        return MESSAGES[locale]["create_ref"].format(kind=kind, ref=payload["ref"], repo=repo)
    return None


def _pull_request(event: Event, locale: str, repo: str) -> str | None:
    payload = event["payload"]
    pr = payload["pull_request"]
    link = f"[{event['repo']['name']}#{pr['number']}]({pr['html_url']})"
    if payload["action"] == "opened":
        return MESSAGES[locale]["pr_opened"].format(link=link)
    if payload["action"] == "closed" and pr.get("merged"):
        return MESSAGES[locale]["pr_merged"].format(link=link)
    return None


def _issue(event: Event, locale: str, repo: str) -> str | None:
    payload = event["payload"]
    issue = payload["issue"]
    link = f"[{event['repo']['name']}#{issue['number']}]({issue['html_url']})"
    key = {"opened": "issue_opened", "closed": "issue_closed"}.get(payload["action"])
    return MESSAGES[locale][key].format(link=link) if key else None


def _release(event: Event, locale: str, repo: str) -> str | None:
    release = event["payload"].get("release") or {}
    tag = release.get("tag_name")
    return MESSAGES[locale]["release"].format(tag=tag, repo=repo) if tag else None


def _simple(key: str) -> Formatter:
    return lambda _event, locale, repo: MESSAGES[locale][key].format(repo=repo)


FORMATTERS: dict[str, Formatter] = {
    "PushEvent": _push,
    "CreateEvent": _create,
    "PullRequestEvent": _pull_request,
    "IssuesEvent": _issue,
    "ReleaseEvent": _release,
    "WatchEvent": _simple("starred"),
    "ForkEvent": _simple("forked"),
    "PublicEvent": _simple("public"),
}


def describe_event(event: Event, locale: str) -> str | None:
    formatter = FORMATTERS.get(event.get("type", ""))
    if formatter is None:
        return None
    name = event["repo"]["name"]
    repo_link = f"[{name}](https://github.com/{name})"
    return formatter(event, locale, repo_link)


def render_activity(events: Iterable[Event], locale: str, limit: int) -> str:
    lines: list[str] = []
    seen: set[str] = set()

    for event in events:
        message = describe_event(event, locale)
        if message is None or message in seen:
            continue
        seen.add(message)

        created = datetime.fromisoformat(event["created_at"].replace("Z", "+00:00")).date()
        lines.append(f"- {message} <sub>· {format_date(created, locale)}</sub>")
        if len(lines) == limit:
            break

    return "\n".join(lines) if lines else text(locale, "no_activity")
