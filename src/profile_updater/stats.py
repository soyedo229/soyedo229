from __future__ import annotations

from collections import defaultdict
from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from datetime import date, timedelta
from typing import Any

DEFAULT_LANGUAGE_COLOR = "#8b949e"


@dataclass(frozen=True)
class Language:
    name: str
    color: str
    size: int
    share: float


@dataclass(frozen=True)
class ProfileStats:
    contributions: int
    commits: int
    pull_requests: int
    current_streak: int
    longest_streak: int
    repositories: int
    stars: int
    followers: int
    languages: tuple[Language, ...]


def build_stats(
    user: Mapping[str, Any],
    today: date,
    language_limit: int = 6,
    ignored_languages: Iterable[str] = (),
) -> ProfileStats:
    repos = user["repositories"]
    contributions = user["contributionsCollection"]
    calendar = contributions["contributionCalendar"]

    days = {
        date.fromisoformat(day["date"]): day["contributionCount"]
        for week in calendar["weeks"]
        for day in week["contributionDays"]
    }
    current, longest = compute_streaks(days, today)

    return ProfileStats(
        contributions=calendar["totalContributions"],
        commits=contributions["totalCommitContributions"],
        pull_requests=contributions["totalPullRequestContributions"],
        current_streak=current,
        longest_streak=longest,
        repositories=repos["totalCount"],
        stars=sum(repo["stargazerCount"] for repo in repos["nodes"]),
        followers=user["followers"]["totalCount"],
        languages=aggregate_languages(repos["nodes"], language_limit, ignored_languages),
    )


def aggregate_languages(
    repos: Iterable[Mapping[str, Any]],
    limit: int,
    ignored: Iterable[str] = (),
) -> tuple[Language, ...]:
    ignored = set(ignored)
    sizes: dict[str, int] = defaultdict(int)
    colors: dict[str, str] = {}

    for repo in repos:
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            if name in ignored:
                continue
            sizes[name] += edge["size"]
            colors[name] = edge["node"]["color"] or DEFAULT_LANGUAGE_COLOR

    total = sum(sizes.values())
    if total == 0:
        return ()

    ranked = sorted(sizes.items(), key=lambda item: (-item[1], item[0]))[:limit]
    return tuple(
        Language(name=name, color=colors[name], size=size, share=size / total)
        for name, size in ranked
    )


def compute_streaks(days: Mapping[date, int], today: date) -> tuple[int, int]:
    """Retorna (sequência atual, maior sequência) de dias com contribuição.

    O dia de hoje ainda está em andamento, então uma sequência que terminou
    ontem continua valendo como atual.
    """
    longest = run = 0
    previous: date | None = None

    for day in sorted(d for d, count in days.items() if count > 0):
        run = run + 1 if previous == day - timedelta(days=1) else 1
        longest = max(longest, run)
        previous = day

    current = 0
    cursor = today if days.get(today, 0) > 0 else today - timedelta(days=1)
    while days.get(cursor, 0) > 0:
        current += 1
        cursor -= timedelta(days=1)

    return current, longest
