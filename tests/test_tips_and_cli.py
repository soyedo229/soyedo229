from datetime import date
from pathlib import Path

import pytest

from profile_updater.cli import run
from profile_updater.config import load_config
from profile_updater.github_api import GitHubError
from profile_updater.tips import load_tips, tip_of_the_day

ROOT = Path(__file__).resolve().parents[1]


def test_every_tip_has_both_languages():
    tips = load_tips(ROOT / "data" / "tips.json")

    assert len(tips) >= 10
    assert all(tip.translations.get("pt") and tip.translations.get("en") for tip in tips)


def test_tip_is_stable_within_a_day_and_rotates():
    tips = load_tips(ROOT / "data" / "tips.json")

    assert tip_of_the_day(tips, date(2026, 12, 7)) is tip_of_the_day(tips, date(2026, 12, 7))
    assert tip_of_the_day(tips, date(2026, 12, 7)) is not tip_of_the_day(tips, date(2026, 12, 8))


class FakeClient:
    def __init__(self, profile=None, events=None):
        self._profile = profile
        self._events = events

    def fetch_profile(self, username):
        if self._profile is None:
            raise GitHubError("sem token")
        return self._profile

    def fetch_public_events(self, username):
        if self._events is None:
            raise GitHubError("offline")
        return self._events


@pytest.fixture
def workspace(tmp_path):
    for name in ("profile.toml", "README.md", "README.en.md", "data/tips.json"):
        target = tmp_path / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text((ROOT / name).read_text(encoding="utf-8"), encoding="utf-8")
    return tmp_path


def test_run_updates_readmes_and_cards(workspace, profile, events, today):
    config = load_config(workspace / "profile.toml")

    changed = run(config, today, FakeClient(profile, events))

    readme = (workspace / "README.md").read_text(encoding="utf-8")
    assert "Enviou 3 commits" in readme
    assert "07/12/2026" in readme
    assert (workspace / "assets" / "stats-pt.svg").exists()
    assert (workspace / "assets" / "languages-en.svg").exists()
    assert len(changed) == 6

    assert run(config, today, FakeClient(profile, events)) == []


def test_run_keeps_going_when_api_fails(workspace, today):
    config = load_config(workspace / "profile.toml")

    run(config, today, FakeClient())

    readme = (workspace / "README.md").read_text(encoding="utf-8")
    assert "💡" in readme
    assert not (workspace / "assets").exists()
