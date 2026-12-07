from profile_updater.activity import describe_event, render_activity

REPO = {"name": "soyedo229/demo"}
LINK = "[soyedo229/demo](https://github.com/soyedo229/demo)"


def test_push_event_in_both_languages():
    event = {"type": "PushEvent", "repo": REPO, "payload": {"size": 2}}

    assert describe_event(event, "pt") == f"⬆️ Enviou 2 commits para {LINK}"
    assert describe_event(event, "en") == f"⬆️ Pushed 2 commits to {LINK}"


def test_push_event_without_commit_count():
    event = {"type": "PushEvent", "repo": REPO, "payload": {}}

    assert describe_event(event, "pt") == f"⬆️ Enviou commits para {LINK}"


def test_merged_pull_request_links_to_pr():
    event = {
        "type": "PullRequestEvent",
        "repo": REPO,
        "payload": {
            "action": "closed",
            "pull_request": {"number": 7, "merged": True, "html_url": "https://x/pull/7"},
        },
    }

    assert describe_event(event, "en") == "✅ Got PR [soyedo229/demo#7](https://x/pull/7) merged"


def test_closed_unmerged_pull_request_is_ignored():
    event = {
        "type": "PullRequestEvent",
        "repo": REPO,
        "payload": {
            "action": "closed",
            "pull_request": {"number": 7, "merged": False, "html_url": "https://x/pull/7"},
        },
    }

    assert describe_event(event, "pt") is None


def test_unknown_events_are_ignored():
    assert describe_event({"type": "GollumEvent", "repo": REPO, "payload": {}}, "pt") is None


def test_render_skips_duplicates_and_unknown_events(events):
    output = render_activity(events, "pt", limit=10).splitlines()

    assert len(output) == 3
    assert output[0].startswith("- ⬆️ Enviou 3 commits")
    assert output[0].endswith("<sub>· 06/12/2026</sub>")
    assert "Deu estrela" in output[1]
    assert "Criou o repositório" in output[2]


def test_render_respects_limit(events):
    assert len(render_activity(events, "en", limit=1).splitlines()) == 1


def test_render_empty_activity():
    assert render_activity([], "pt", limit=5) == "_Nenhuma atividade pública recente._"
