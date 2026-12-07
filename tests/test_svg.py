import xml.etree.ElementTree as ET

from profile_updater.stats import Language, build_stats
from profile_updater.svg import render_languages_card, render_stats_card


def test_stats_card_is_valid_svg_with_values(profile, today):
    svg = render_stats_card(build_stats(profile, today), "pt")

    ET.fromstring(svg)
    assert "Estatísticas no GitHub" in svg
    assert "3 dias" in svg
    assert "prefers-color-scheme: dark" in svg


def test_stats_card_uses_singular_day(profile, today):
    profile["contributionsCollection"]["contributionCalendar"]["weeks"] = [
        {"contributionDays": [{"date": today.isoformat(), "contributionCount": 1}]}
    ]

    assert ">1 day<" in render_stats_card(build_stats(profile, today), "en")


def test_languages_card_escapes_names_and_rejects_bad_colors():
    languages = (Language(name="C<script>", color="red;}", size=10, share=1.0),)

    svg = render_languages_card(languages, "en")

    ET.fromstring(svg)
    assert "C&lt;script&gt;" in svg
    assert 'fill="#8b949e"' in svg


def test_languages_card_uses_locale_decimal_separator():
    languages = (Language(name="Python", color="#3572A5", size=1, share=0.625),)

    assert "62,5%" in render_languages_card(languages, "pt")
    assert "62.5%" in render_languages_card(languages, "en")


def test_languages_card_empty_state():
    svg = render_languages_card((), "pt")

    ET.fromstring(svg)
    assert "Ainda não há código público" in svg
