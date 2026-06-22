# Contributing

This is a curated directory of public **speech services and models** (TTS, STT,
realtime voice). Listings are pointers to upstream products/projects (name,
provider, attributes, links) — no third-party code or weights are vendored.

## Add or update an entry

1. Edit [`data.py`](data.py) — add a `Service(...)` with accurate provider,
   category, license, feature flags (streaming/voice_cloning/open_weights),
   free-tier note, languages note, and homepage/repo.
   Cite public docs; omit anything you can't verify rather than guessing.
2. Run `python main.py generate` to refresh `README.md`.
3. Run `pytest -q`.
4. Open a PR linking the product/project.

## Quality bar

- Use `proprietary` for closed APIs; record the actual OSS license otherwise.
- `python main.py generate` must leave `README.md` unchanged in CI.
