from __future__ import annotations

import re
from xml.sax.saxutils import escape

from profile_updater.i18n import format_days, format_number, text
from profile_updater.stats import DEFAULT_LANGUAGE_COLOR, Language, ProfileStats

WIDTH = 400
HEIGHT = 240
PADDING = 24
HEX_COLOR = re.compile(r"^#[0-9a-fA-F]{3,8}$")

STYLE = """
.card { fill: #ffffff; stroke: #d0d7de; }
.title { font: 600 16px 'Segoe UI', Ubuntu, 'Helvetica Neue', Arial, sans-serif; fill: #1f2328; }
.label { font: 400 13px 'Segoe UI', Ubuntu, 'Helvetica Neue', Arial, sans-serif; fill: #59636e; }
.value { font: 600 13px 'Segoe UI', Ubuntu, 'Helvetica Neue', Arial, sans-serif; fill: #1f2328; }
.accent { fill: #0969da; }
.track { fill: #eaeef2; }
.muted { font: 400 13px 'Segoe UI', Ubuntu, sans-serif; fill: #59636e; }
.row { opacity: 0; animation: fade-in 0.45s ease-out forwards; }
.bar { transform-box: fill-box; transform-origin: left; animation: grow 0.8s ease-out both; }
@keyframes fade-in { from { opacity: 0; } to { opacity: 1; } }
@keyframes grow { from { transform: scaleX(0); } to { transform: scaleX(1); } }
@media (prefers-color-scheme: dark) {
  .card { fill: #0d1117; stroke: #30363d; }
  .title, .value { fill: #e6edf3; }
  .label, .muted { fill: #9198a1; }
  .accent { fill: #58a6ff; }
  .track { fill: #21262d; }
}
@media (prefers-reduced-motion: reduce) {
  .row, .bar { animation: none; opacity: 1; }
}
"""


def _frame(title: str, body: str, description: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" '
        f'viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-labelledby="title desc">\n'
        f'<title id="title">{escape(title)}</title>\n'
        f'<desc id="desc">{escape(description)}</desc>\n'
        f"<style>{STYLE}</style>\n"
        f'<rect class="card" x="0.5" y="0.5" rx="10" width="{WIDTH - 1}" height="{HEIGHT - 1}"/>\n'
        f'<text class="title" x="{PADDING}" y="38">{escape(title)}</text>\n'
        f"{body}\n"
        "</svg>\n"
    )


def _safe_color(color: str) -> str:
    return color if HEX_COLOR.match(color) else DEFAULT_LANGUAGE_COLOR


def render_stats_card(stats: ProfileStats, locale: str) -> str:
    metrics = [
        ("contributions", format_number(stats.contributions, locale), True),
        ("commits", format_number(stats.commits, locale), False),
        ("current_streak", format_days(stats.current_streak, locale), True),
        ("longest_streak", format_days(stats.longest_streak, locale), False),
        ("pull_requests", format_number(stats.pull_requests, locale), False),
        ("repositories", format_number(stats.repositories, locale), False),
        ("stars", format_number(stats.stars, locale), False),
        ("followers", format_number(stats.followers, locale), False),
    ]

    rows = []
    for index, (key, value, highlight) in enumerate(metrics):
        y = 72 + index * 21
        value_class = "value accent" if highlight else "value"
        rows.append(
            f'<g class="row" style="animation-delay:{index * 70}ms">'
            f'<text class="label" x="{PADDING}" y="{y}">{escape(text(locale, key))}</text>'
            f'<text class="{value_class}" x="{WIDTH - PADDING}" y="{y}" '
            f'text-anchor="end">{escape(value)}</text></g>'
        )

    summary = ", ".join(f"{text(locale, key)}: {value}" for key, value, _ in metrics)
    return _frame(text(locale, "stats_title"), "\n".join(rows), summary)


def render_languages_card(languages: tuple[Language, ...], locale: str) -> str:
    title = text(locale, "languages_title")
    if not languages:
        message = text(locale, "no_languages")
        empty = f'<text class="muted" x="{PADDING}" y="80">{escape(message)}</text>'
        return _frame(title, empty, message)

    bar_width = WIDTH - 2 * PADDING
    rows = []
    for index, language in enumerate(languages):
        y = 70 + index * 27
        percent = f"{language.share * 100:.1f}%"
        if locale == "pt":
            percent = percent.replace(".", ",")
        fill_width = max(language.share * bar_width, 2)
        delay = index * 90
        rows.append(
            f'<g class="row" style="animation-delay:{delay}ms">'
            f'<text class="value" x="{PADDING}" y="{y}">{escape(language.name)}</text>'
            f'<text class="label" x="{WIDTH - PADDING}" y="{y}" text-anchor="end">{percent}</text>'
            f'<rect class="track" x="{PADDING}" y="{y + 7}" rx="3" width="{bar_width}" height="6"/>'
            f'<rect class="bar" style="animation-delay:{delay + 150}ms" x="{PADDING}" '
            f'y="{y + 7}" rx="3" width="{fill_width:.1f}" height="6" '
            f'fill="{_safe_color(language.color)}"/></g>'
        )

    summary = ", ".join(f"{lang.name} {lang.share:.0%}" for lang in languages)
    return _frame(title, "\n".join(rows), summary)
