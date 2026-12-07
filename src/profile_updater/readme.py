from __future__ import annotations

import re
from pathlib import Path


class SectionNotFoundError(LookupError):
    pass


def replace_section(document: str, name: str, content: str, *, inline: bool = False) -> str:
    """Substitui o trecho entre <!-- NAME:START --> e <!-- NAME:END -->."""
    pattern = re.compile(
        rf"(<!--\s*{re.escape(name)}:START\s*-->)(.*?)(<!--\s*{re.escape(name)}:END\s*-->)",
        re.DOTALL,
    )
    if not pattern.search(document):
        raise SectionNotFoundError(f"Marcadores da seção '{name}' não encontrados.")

    body = content if inline else f"\n{content}\n"
    return pattern.sub(lambda match: f"{match.group(1)}{body}{match.group(3)}", document, count=1)


def write_if_changed(path: Path, content: str) -> bool:
    if path.exists() and path.read_text(encoding="utf-8") == content:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return True
