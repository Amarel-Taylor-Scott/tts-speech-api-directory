"""TTS & Speech API Directory — CLI.

Search, filter, and export a curated registry of TTS / STT / realtime voice
services and models, and regenerate the README from it.
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict
from pathlib import Path

from __version__ import __version__
from data import SERVICES, Category, Service


def _matches(s: Service, query: str) -> bool:
    q = query.lower()
    hay = " ".join([s.name, s.provider, s.category.value, s.license,
                    s.languages, " ".join(s.tags)]).lower()
    return q in hay


def _to_dict(s: Service) -> dict:
    out = asdict(s)
    out["category"] = s.category.value
    out["tags"] = list(s.tags)
    return out


def _print_table(services: list[Service]) -> None:
    if not services:
        print("No services matched.")
        return
    width = max(len(s.name) for s in services)
    for s in sorted(services, key=lambda s: (s.category.value, s.name.lower())):
        openw = "🔓" if s.open_weights else "🔒"
        feats = ("🔊" if s.streaming else " ") + ("🧬" if s.voice_cloning else " ")
        print(f"{openw} {feats} {s.name.ljust(width)}  {s.provider:<22} [{s.category.label}]")


def cmd_list(args: argparse.Namespace) -> int:
    services = list(SERVICES)
    if args.category:
        services = [s for s in services if s.category.value == args.category]
    if args.open:
        services = [s for s in services if s.open_weights]
    if args.cloning:
        services = [s for s in services if s.voice_cloning]
    if args.streaming:
        services = [s for s in services if s.streaming]
    _print_table(services)
    print(f"\n{len(services)} service(s).")
    return 0


def cmd_search(args: argparse.Namespace) -> int:
    services = [s for s in SERVICES if _matches(s, args.query)]
    _print_table(services)
    print(f"\n{len(services)} match(es) for {args.query!r}.")
    return 0


def cmd_categories(_: argparse.Namespace) -> int:
    counts: dict[str, int] = {}
    for s in SERVICES:
        counts[s.category.label] = counts.get(s.category.label, 0) + 1
    width = max(len(k) for k in counts)
    for label in sorted(counts):
        print(f"{label.ljust(width)}  {counts[label]}")
    print(f"\n{len(counts)} categories, {len(SERVICES)} services.")
    return 0


def cmd_stats(_: argparse.Namespace) -> int:
    openw = sum(1 for s in SERVICES if s.open_weights)
    print(f"services:      {len(SERVICES)}")
    print(f"open weights:  {openw}")
    print(f"proprietary:   {len(SERVICES) - openw}")
    print(f"streaming:     {sum(1 for s in SERVICES if s.streaming)}")
    print(f"voice cloning: {sum(1 for s in SERVICES if s.voice_cloning)}")
    print(f"categories:    {len({s.category for s in SERVICES})}")
    return 0


def cmd_export(args: argparse.Namespace) -> int:
    rows = [_to_dict(s) for s in SERVICES]
    if args.format == "json":
        print(json.dumps(rows, indent=2))
    else:
        import csv
        cols = ["name", "provider", "category", "license", "streaming",
                "voice_cloning", "open_weights", "free_tier", "languages", "homepage", "repo"]
        w = csv.writer(sys.stdout)
        w.writerow(cols)
        for r in rows:
            w.writerow([r.get(c, "") for c in cols])
    return 0


def cmd_generate(_: argparse.Namespace) -> int:
    from report import generate
    readme = Path(__file__).parent / "README.md"
    readme.write_text(generate() + "\n", encoding="utf-8")
    print(f"Wrote {readme} ({len(SERVICES)} services).")
    return 0


def cmd_version(_: argparse.Namespace) -> int:
    print(f"tts-speech-api-directory {__version__}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="tts-dir", description="TTS & Speech API Directory CLI")
    p.add_argument("-V", "--version", action="version", version=f"%(prog)s {__version__}")
    sub = p.add_subparsers(dest="command")

    pl = sub.add_parser("list", help="List services")
    pl.add_argument("--category", choices=[c.value for c in Category])
    pl.add_argument("--open", action="store_true", help="Only open-weight")
    pl.add_argument("--cloning", action="store_true", help="Only voice-cloning")
    pl.add_argument("--streaming", action="store_true", help="Only streaming")
    pl.set_defaults(func=cmd_list)

    ps = sub.add_parser("search", help="Search name/provider/tags")
    ps.add_argument("query")
    ps.set_defaults(func=cmd_search)

    sub.add_parser("categories", help="List categories + counts").set_defaults(func=cmd_categories)
    sub.add_parser("stats", help="Registry statistics").set_defaults(func=cmd_stats)

    pe = sub.add_parser("export", help="Export the registry")
    pe.add_argument("--format", choices=["json", "csv"], default="json")
    pe.set_defaults(func=cmd_export)

    sub.add_parser("generate", help="Regenerate README.md").set_defaults(func=cmd_generate)
    sub.add_parser("version", help="Print version").set_defaults(func=cmd_version)
    return p


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    if not getattr(args, "command", None):
        parser.print_help()
        sys.exit(0)
    sys.exit(args.func(args))


if __name__ == "__main__":
    main()
