from __future__ import annotations

import argparse
import logging
import os
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from profile_updater.activity import render_activity
from profile_updater.config import Config, load_config
from profile_updater.github_api import GitHubClient, GitHubError
from profile_updater.i18n import SUPPORTED_LOCALES, format_date, text
from profile_updater.readme import replace_section, write_if_changed
from profile_updater.stats import ProfileStats, build_stats
from profile_updater.svg import render_languages_card, render_stats_card
from profile_updater.tips import load_tips, render_tip, tip_of_the_day

log = logging.getLogger("profile_updater")

TIMEZONE = ZoneInfo("America/Cuiaba")


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="profile-updater",
        description="Atualiza o README do perfil com estatísticas, atividade e dica do dia.",
    )
    parser.add_argument("--config", type=Path, default=Path("profile.toml"))
    parser.add_argument(
        "--date",
        type=date.fromisoformat,
        help="Data de referência no formato AAAA-MM-DD (padrão: hoje).",
    )
    parser.add_argument(
        "--dry-run", action="store_true", help="Mostra o que mudaria sem gravar arquivos."
    )
    parser.add_argument("-v", "--verbose", action="store_true")
    return parser.parse_args(argv)


def update_readme(
    path: Path,
    locale: str,
    *,
    activity: str | None,
    tip: str,
    today: date,
) -> str:
    document = path.read_text(encoding="utf-8")
    if activity is not None:
        document = replace_section(document, "ACTIVITY", activity)
    document = replace_section(document, "TIP", tip)
    updated = f"{text(locale, 'updated_at')} {format_date(today, locale)}"
    return replace_section(document, "UPDATED", updated, inline=True)


def run(config: Config, today: date, client: GitHubClient, dry_run: bool = False) -> list[Path]:
    tip = tip_of_the_day(load_tips(config.tips_file), today)

    stats: ProfileStats | None = None
    try:
        profile = client.fetch_profile(config.username)
        stats = build_stats(profile, today, config.language_limit, config.ignored_languages)
    except GitHubError as error:
        log.warning("Estatísticas não atualizadas: %s", error)

    events = None
    try:
        events = client.fetch_public_events(config.username)
    except GitHubError as error:
        log.warning("Atividade recente não atualizada: %s", error)

    outputs: dict[Path, str] = {}
    for target in config.readmes:
        if target.locale not in SUPPORTED_LOCALES:
            raise ValueError(f"Idioma não suportado: {target.locale}")

        if stats is not None:
            assets = config.assets_dir
            outputs[assets / f"stats-{target.locale}.svg"] = render_stats_card(stats, target.locale)
            outputs[assets / f"languages-{target.locale}.svg"] = render_languages_card(
                stats.languages, target.locale
            )

        activity = None
        if events is not None:
            activity = render_activity(events, target.locale, config.activity_limit)

        outputs[target.path] = update_readme(
            target.path,
            target.locale,
            activity=activity,
            tip=render_tip(tip, target.locale),
            today=today,
        )

    changed = []
    for path, content in outputs.items():
        if dry_run:
            log.info("[dry-run] %s (%d bytes)", path, len(content))
            continue
        if write_if_changed(path, content):
            changed.append(path)
            log.info("Atualizado: %s", path)

    return changed


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(levelname)s %(message)s",
    )

    config = load_config(args.config)
    today = args.date or datetime.now(TIMEZONE).date()
    client = GitHubClient(token=os.environ.get("GITHUB_TOKEN"))

    changed = run(config, today, client, dry_run=args.dry_run)
    if not args.dry_run and not changed:
        log.info("Nada para atualizar.")
    return 0
