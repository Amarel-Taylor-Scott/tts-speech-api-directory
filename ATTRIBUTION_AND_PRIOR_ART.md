# Attribution, Prior Art, and Originality Notice

This repository contains **original, clean-room Python standard library code and curated catalog metadata** released under the MIT License ([LICENSE](LICENSE)). No third-party model weights, audio datasets, or proprietary SDKs are copied or vendored into this repository; each catalogued speech model or API remains governed by its own upstream license and terms of use.

| Concept / Standard Used | Foundational Author(s) / Body | Reference | Our Implementation |
| --- | --- | --- | --- |
| Real-Time Audio & Voice Transport Taxonomy | IETF / W3C WebRTC Working Group | WebRTC & low-latency streaming speech pipeline architecture | `streaming`, `voice_cloning`, and `realtime_voice` capability taxonomy in `data.py` and `report.py`. |
| Software & Model License Identification | Linux Foundation / SPDX Workgroup; Creative Commons | SPDX License List & CC-BY / CC-BY-NC model-weight distinction | Explicit code-vs-weights license metadata (`MIT`, `Apache-2.0`, `CC-BY-NC`, `proprietary`) in `data.py`. |
| Tabular Catalog Serialization | Y. Shafranovich | IETF RFC 4180 (CSV Format) | Deterministic JSON and RFC 4180 CSV export in `main.py` (`cmd_export`). |

Please report any license metadata correction or attribution request via the repository issue tracker.
