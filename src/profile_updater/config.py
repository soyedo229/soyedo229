from __future__ import annotations

import tomllib
from dataclasses import dataclass, field
from pathlib import Path


@dataclass(frozen=True)
class ReadmeTarget:
    locale: str
    path: Path


@dataclass(frozen=True)
class Config:
    username: str
    readmes: tuple[ReadmeTarget, ...]
    activity_limit: int = 6
    language_limit: int = 6
    ignored_languages: frozenset[str] = field(default_factory=frozenset)
    assets_dir: Path = Path("assets")
    tips_file: Path = Path("data/tips.json")


def load_config(path: Path) -> Config:
    data = tomllib.loads(path.read_text(encoding="utf-8"))
    root = path.parent

    readmes = tuple(
        ReadmeTarget(locale=item["locale"], path=root / item["path"]) for item in data["readme"]
    )
    if not readmes:
        raise ValueError("profile.toml precisa de pelo menos uma seção [[readme]].")

    return Config(
        username=data["github"]["username"],
        readmes=readmes,
        activity_limit=data.get("activity", {}).get("limit", 6),
        language_limit=data.get("languages", {}).get("limit", 6),
        ignored_languages=frozenset(data.get("languages", {}).get("ignore", [])),
        assets_dir=root / "assets",
        tips_file=root / "data" / "tips.json",
    )
