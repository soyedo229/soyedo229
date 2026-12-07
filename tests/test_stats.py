from datetime import date, timedelta

from profile_updater.stats import aggregate_languages, build_stats, compute_streaks


def test_build_stats_summarizes_profile(profile, today):
    stats = build_stats(profile, today)

    assert stats.contributions == 11
    assert stats.commits == 9
    assert stats.pull_requests == 2
    assert stats.repositories == 2
    assert stats.stars == 4
    assert stats.followers == 12
    assert stats.current_streak == 3
    assert stats.longest_streak == 3


def test_languages_are_ranked_by_size_with_shares():
    repos = [
        {"languages": {"edges": [{"size": 300, "node": {"name": "Python", "color": "#3572A5"}}]}},
        {"languages": {"edges": [{"size": 100, "node": {"name": "Go", "color": None}}]}},
    ]

    languages = aggregate_languages(repos, limit=5)

    assert [lang.name for lang in languages] == ["Python", "Go"]
    assert languages[0].share == 0.75
    assert languages[1].color == "#8b949e"


def test_languages_respect_limit_and_ignore_list(profile):
    languages = aggregate_languages(profile["repositories"]["nodes"], limit=1, ignored={"HTML"})

    assert len(languages) == 1
    assert languages[0].name == "Python"
    assert languages[0].share == 0.75


def test_languages_empty_when_no_code():
    assert aggregate_languages([{"languages": {"edges": []}}], limit=5) == ()


def test_current_streak_counts_today():
    today = date(2026, 12, 7)
    days = {today: 1, today - timedelta(days=1): 1}

    assert compute_streaks(days, today) == (2, 2)


def test_current_streak_survives_until_end_of_day():
    today = date(2026, 12, 7)
    days = {today: 0, today - timedelta(days=1): 4, today - timedelta(days=2): 1}

    assert compute_streaks(days, today) == (2, 2)


def test_broken_streak_resets_current_but_keeps_longest():
    today = date(2026, 12, 7)
    days = {date(2026, 11, d): 1 for d in range(1, 6)}
    days[today - timedelta(days=2)] = 1

    assert compute_streaks(days, today) == (0, 5)
