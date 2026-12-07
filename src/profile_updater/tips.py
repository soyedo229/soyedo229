from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import date
from pathlib import Path


@dataclass(frozen=True)
class Tip:
    translations: dict[str, str]

    def in_locale(self, locale: str) -> str:
        return self.translations.get(locale) or self.translations["pt"]


def load_tips(path: Path) -> tuple[Tip, ...]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    tips = tuple(Tip(translations=item) for item in raw)
    if not tips:
        raise ValueError(f"Nenhuma dica encontrada em {path}.")
    return tips


def tip_of_the_day(tips: tuple[Tip, ...], day: date) -> Tip:
    """Escolhe a dica de forma determinística: mesmo dia, mesma dica nos dois idiomas."""
    return tips[day.toordinal() % len(tips)]


def render_tip(tip: Tip, locale: str) -> str:
    return f"> 💡 {tip.in_locale(locale)}"
