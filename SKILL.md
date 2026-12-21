---
name: tts-speech-api-directory
description: Pure-stdlib curated directory and CLI for text-to-speech (TTS) APIs, open-weight TTS models, speech-to-text (STT/ASR) services, and realtime voice-agent platforms with streaming, voice-cloning, and license metadata.
---

# tts-speech-api-directory

Use this skill to list, filter (by category, open weights, streaming, or voice cloning), search, export, and regenerate the curated directory of TTS, STT, and realtime voice-agent services (`tts-dir` / `python3 main.py`).

## Guarantees and Scope

- Pure Python 3.10+ standard library runtime (`argparse`, `csv`, `dataclasses`, `enum`, `json`, `pathlib`): zero third-party runtime dependencies, zero vendored weights, and zero network calls.
- Schema-validated catalog (`data.py`): every `Service` record captures `name`, `provider`, `category` (`tts_api`, `tts_open`, `stt_api`, `stt_open`, `realtime_voice`), verified `license`, `streaming`, `voice_cloning`, `open_weights`, `free_tier`, `languages`, links, and `tags`.
- Deterministic `README.md` generation (`report.py` via `python3 main.py generate`) verified in CI via `git diff --exit-code README.md`.

## Deterministic CLI Workflow

```bash
# 1. List all speech services or filter by open weights, streaming, and voice cloning
python3 main.py list
python3 main.py list --open
python3 main.py list --open --cloning
python3 main.py list --category realtime_voice

# 2. Search across service names, providers, languages, and tags
python3 main.py search low-latency
python3 main.py search onnx
python3 main.py stats

# 3. Export machine-readable JSON or CSV
python3 main.py export --format json
python3 main.py export --format csv > /tmp/tts_speech.csv

# 4. Regenerate README.md after updating data.py or report.py and run tests
python3 main.py generate
PYTHONPATH=. python3 -m pytest -q
```

## Continuous `0-100` Analog Confidence Calibration

When routing voice-agent turns and storing synthesized or transcribed dialogue inside an **Analog `0-100` Org Brain** (`org-brain-generator`), attach continuous `0-100%` (`0-100`) Analog Confidence, Signal Strength, Freshness, and Contention weights calibrated around **`70%` (`70/100`) Default Usable Confidence** (`default_usable_confidence_0_100 = 70`), keeping sub-`70%` low-SNR utterances retained in the analog manifold with their exact `0-100` score.

## Reference Files

- Generated catalog overview: [README.md](README.md)
- LLM discovery index: [llms.txt](llms.txt)
- Attribution and prior-art notice: [ATTRIBUTION_AND_PRIOR_ART.md](ATTRIBUTION_AND_PRIOR_ART.md)
- License terms: [LICENSE](LICENSE)
