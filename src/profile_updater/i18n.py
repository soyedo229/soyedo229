from __future__ import annotations

from datetime import date

TEXTS: dict[str, dict[str, str]] = {
    "pt": {
        "stats_title": "Estatísticas no GitHub",
        "languages_title": "Linguagens mais usadas",
        "contributions": "Contribuições (12 meses)",
        "commits": "Commits (12 meses)",
        "current_streak": "Sequência atual",
        "longest_streak": "Maior sequência",
        "pull_requests": "Pull requests",
        "repositories": "Repositórios",
        "stars": "Estrelas recebidas",
        "followers": "Seguidores",
        "day": "dia",
        "days": "dias",
        "no_languages": "Ainda não há código público por aqui.",
        "no_activity": "_Nenhuma atividade pública recente._",
        "updated_at": "Atualizado automaticamente em",
    },
    "en": {
        "stats_title": "GitHub Stats",
        "languages_title": "Most Used Languages",
        "contributions": "Contributions (12 months)",
        "commits": "Commits (12 months)",
        "current_streak": "Current streak",
        "longest_streak": "Longest streak",
        "pull_requests": "Pull requests",
        "repositories": "Repositories",
        "stars": "Stars earned",
        "followers": "Followers",
        "day": "day",
        "days": "days",
        "no_languages": "No public code here yet.",
        "no_activity": "_No recent public activity._",
        "updated_at": "Automatically updated on",
    },
}

SUPPORTED_LOCALES = frozenset(TEXTS)


def text(locale: str, key: str) -> str:
    return TEXTS[locale][key]


def format_number(value: int, locale: str) -> str:
    formatted = f"{value:,}"
    return formatted.replace(",", ".") if locale == "pt" else formatted


def format_date(value: date, locale: str) -> str:
    if locale == "pt":
        return value.strftime("%d/%m/%Y")
    return f"{value.strftime('%b')} {value.day}, {value.year}"


def format_days(value: int, locale: str) -> str:
    unit = text(locale, "day" if value == 1 else "days")
    return f"{format_number(value, locale)} {unit}"
