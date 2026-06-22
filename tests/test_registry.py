"""Registry integrity + CLI smoke tests (pure stdlib, no network)."""

from __future__ import annotations

import json

import data
import report
import main as cli


def test_registry_nonempty():
    assert len(data.SERVICES) >= 20


def test_unique_names():
    names = [s.name for s in data.SERVICES]
    assert len(names) == len(set(names)), "duplicate names"


def test_every_entry_has_link_and_fields():
    for s in data.SERVICES:
        assert s.homepage or s.repo, f"{s.name} has no homepage/repo"
        assert isinstance(s.category, data.Category)
        assert s.provider.strip() and s.license.strip()


def test_report_generates_markdown():
    md = report.generate()
    assert md.startswith("<!-- AUTO-GENERATED")
    assert "# 🗣️ TTS & Speech API Directory" in md
    for label in {s.category.label for s in data.SERVICES}:
        assert f"### {label}" in md


def test_export_json_roundtrips():
    rows = [cli._to_dict(s) for s in data.SERVICES]
    back = json.loads(json.dumps(rows))
    assert len(back) == len(data.SERVICES)
    assert all("name" in r and "category" in r for r in back)


def test_cli_parser_builds():
    parser = cli.build_parser()
    ns = parser.parse_args(["list", "--open", "--cloning"])
    assert ns.func is cli.cmd_list and ns.open and ns.cloning
    ns = parser.parse_args(["search", "elevenlabs"])
    assert ns.func is cli.cmd_search
