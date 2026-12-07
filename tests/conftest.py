from __future__ import annotations

from datetime import date, timedelta

import pytest


def make_calendar(counts: dict[date, int], start: date, end: date) -> dict:
    days = []
    current = start
    while current <= end:
        days.append({"date": current.isoformat(), "contributionCount": counts.get(current, 0)})
        current += timedelta(days=1)
    weeks = [{"contributionDays": days[i : i + 7]} for i in range(0, len(days), 7)]
    return {"totalContributions": sum(counts.values()), "weeks": weeks}


@pytest.fixture
def today() -> date:
    return date(2026, 12, 7)


@pytest.fixture
def profile(today: date) -> dict:
    counts = {today - timedelta(days=n): 2 for n in range(1, 4)}
    counts[date(2026, 11, 1)] = 5
    return {
        "followers": {"totalCount": 12},
        "repositories": {
            "totalCount": 2,
            "nodes": [
                {
                    "stargazerCount": 3,
                    "languages": {
                        "edges": [
                            {"size": 3000, "node": {"name": "Python", "color": "#3572A5"}},
                            {"size": 1000, "node": {"name": "HTML", "color": "#e34c26"}},
                        ]
                    },
                },
                {
                    "stargazerCount": 1,
                    "languages": {
                        "edges": [
                            {"size": 1000, "node": {"name": "JavaScript", "color": "#f1e05a"}},
                        ]
                    },
                },
            ],
        },
        "contributionsCollection": {
            "totalCommitContributions": 9,
            "totalPullRequestContributions": 2,
            "contributionCalendar": make_calendar(counts, date(2025, 12, 7), today),
        },
    }


@pytest.fixture
def events() -> list[dict]:
    repo = {"name": "soyedo229/helpdesk-toolkit"}
    return [
        {
            "type": "PushEvent",
            "repo": repo,
            "payload": {"size": 3},
            "created_at": "2026-12-06T21:10:00Z",
        },
        {
            "type": "PushEvent",
            "repo": repo,
            "payload": {"size": 3},
            "created_at": "2026-12-06T20:00:00Z",
        },
        {
            "type": "WatchEvent",
            "repo": {"name": "python/cpython"},
            "payload": {"action": "started"},
            "created_at": "2026-12-05T12:00:00Z",
        },
        {
            "type": "MemberEvent",
            "repo": repo,
            "payload": {},
            "created_at": "2026-12-04T12:00:00Z",
        },
        {
            "type": "CreateEvent",
            "repo": repo,
            "payload": {"ref_type": "repository", "ref": None},
            "created_at": "2026-12-01T09:00:00Z",
        },
    ]
