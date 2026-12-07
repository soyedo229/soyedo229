import pytest

from profile_updater.readme import SectionNotFoundError, replace_section, write_if_changed

DOCUMENT = """# Perfil
<!-- ACTIVITY:START -->
conteúdo antigo
<!-- ACTIVITY:END -->
<sub><!-- UPDATED:START -->ontem<!-- UPDATED:END --></sub>
"""


def test_replaces_block_section():
    result = replace_section(DOCUMENT, "ACTIVITY", "- novo item")

    assert "conteúdo antigo" not in result
    assert "<!-- ACTIVITY:START -->\n- novo item\n<!-- ACTIVITY:END -->" in result


def test_replaces_inline_section():
    result = replace_section(DOCUMENT, "UPDATED", "hoje", inline=True)

    assert "<!-- UPDATED:START -->hoje<!-- UPDATED:END -->" in result


def test_replacement_is_idempotent():
    once = replace_section(DOCUMENT, "ACTIVITY", "- item")

    assert replace_section(once, "ACTIVITY", "- item") == once


def test_content_with_backslashes_is_kept_literally():
    result = replace_section(DOCUMENT, "ACTIVITY", r"C:\Users\edu \1")

    assert r"C:\Users\edu \1" in result


def test_missing_section_raises():
    with pytest.raises(SectionNotFoundError):
        replace_section(DOCUMENT, "TIP", "dica")


def test_write_if_changed(tmp_path):
    path = tmp_path / "README.md"

    assert write_if_changed(path, "a") is True
    assert write_if_changed(path, "a") is False
    assert write_if_changed(path, "b") is True
