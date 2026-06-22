"""TTS & Speech API Directory — curated registry.

A catalog of speech services and models: text-to-speech (TTS) APIs, open-weight
TTS models, speech-to-text (STT/ASR) APIs and models, and realtime voice-agent
platforms/frameworks. Entries are public products/projects catalogued with
links — no third-party code or model weights are vendored here.

Each entry records: name, provider, category, whether it streams, supports voice
cloning, ships open weights, license, a short free-tier note, a languages note,
and links. Specs reflect public docs at time of writing — verify against the
provider. Curation is best-effort and community-correctable via PRs; uncertain
fields are omitted rather than guessed.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class Category(Enum):
    tts_api = "tts_api"
    tts_open = "tts_open"
    stt_api = "stt_api"
    stt_open = "stt_open"
    realtime_voice = "realtime_voice"

    @property
    def label(self) -> str:
        return {
            "tts_api": "Text-to-Speech APIs (Proprietary)",
            "tts_open": "Text-to-Speech (Open-Weight)",
            "stt_api": "Speech-to-Text APIs (Proprietary)",
            "stt_open": "Speech-to-Text (Open-Weight)",
            "realtime_voice": "Realtime / Voice-Agent Platforms",
        }[self.value]


@dataclass(frozen=True)
class Service:
    name: str
    provider: str
    category: Category
    license: str                  # "proprietary" for closed APIs
    streaming: bool = False        # low-latency streaming output supported
    voice_cloning: bool = False    # custom/instant voice cloning
    open_weights: bool = False
    free_tier: str = ""            # short note, e.g. "free credits", "free tier", ""
    languages: str = ""            # short note, e.g. "30+ langs", "English"
    homepage: str = ""
    repo: str = ""
    tags: tuple[str, ...] = field(default_factory=tuple)


# ---------------------------------------------------------------------------
# Registry — curated, public speech services / models (links only).
# ---------------------------------------------------------------------------
SERVICES: list[Service] = [
    # --- TTS APIs (proprietary) ---
    Service("ElevenLabs", "ElevenLabs", Category.tts_api, "proprietary",
            streaming=True, voice_cloning=True, free_tier="free tier (limited chars)",
            languages="30+ languages", homepage="https://elevenlabs.io",
            tags=("realistic", "cloning", "dubbing")),
    Service("OpenAI TTS", "OpenAI", Category.tts_api, "proprietary",
            streaming=True, free_tier="paid (usage-based)", languages="multilingual",
            homepage="https://platform.openai.com/docs/guides/text-to-speech",
            tags=("gpt-4o-mini-tts", "steerable")),
    Service("Cartesia Sonic", "Cartesia", Category.tts_api, "proprietary",
            streaming=True, voice_cloning=True, free_tier="free credits",
            languages="15+ languages", homepage="https://cartesia.ai",
            tags=("ultra-low-latency", "ssm")),
    Service("Deepgram Aura", "Deepgram", Category.tts_api, "proprietary",
            streaming=True, free_tier="free credits", languages="English (expanding)",
            homepage="https://deepgram.com/product/text-to-speech",
            tags=("low-latency", "agents")),
    Service("PlayHT / Play.ai", "PlayHT", Category.tts_api, "proprietary",
            streaming=True, voice_cloning=True, free_tier="free tier",
            languages="multilingual", homepage="https://play.ht",
            tags=("cloning", "voice-agents")),
    Service("LMNT", "LMNT", Category.tts_api, "proprietary",
            streaming=True, voice_cloning=True, free_tier="free tier",
            languages="multilingual", homepage="https://lmnt.com",
            tags=("realtime",)),
    Service("Rime", "Rime", Category.tts_api, "proprietary",
            streaming=True, free_tier="free credits", languages="English",
            homepage="https://rime.ai", tags=("conversational", "agents")),
    Service("Hume Octave", "Hume AI", Category.tts_api, "proprietary",
            streaming=True, voice_cloning=True, free_tier="free credits",
            languages="multilingual", homepage="https://hume.ai",
            tags=("expressive", "emotion")),
    Service("Azure AI Speech", "Microsoft", Category.tts_api, "proprietary",
            streaming=True, voice_cloning=True, free_tier="free tier (F0)",
            languages="140+ languages/locales", homepage="https://azure.microsoft.com/products/ai-services/ai-speech",
            tags=("neural-voices", "enterprise")),
    Service("Google Cloud TTS", "Google", Category.tts_api, "proprietary",
            streaming=True, free_tier="free monthly quota", languages="50+ languages",
            homepage="https://cloud.google.com/text-to-speech",
            tags=("chirp3", "wavenet")),
    Service("Amazon Polly", "AWS", Category.tts_api, "proprietary",
            streaming=True, free_tier="free tier (12 mo)", languages="many languages",
            homepage="https://aws.amazon.com/polly", tags=("neural", "aws")),
    Service("Resemble AI", "Resemble AI", Category.tts_api, "proprietary",
            streaming=True, voice_cloning=True, free_tier="trial",
            languages="multilingual", homepage="https://www.resemble.ai",
            tags=("cloning", "localization")),

    # --- TTS open-weight ---
    Service("Coqui XTTS-v2", "Coqui (community)", Category.tts_open, "Coqui Public Model License",
            voice_cloning=True, open_weights=True, languages="17 languages",
            repo="https://github.com/coqui-ai/TTS", tags=("cloning", "multilingual")),
    Service("Piper", "Rhasspy / OHF", Category.tts_open, "MIT",
            open_weights=True, free_tier="free/local", languages="many languages",
            repo="https://github.com/rhasspy/piper", tags=("fast", "edge", "onnx")),
    Service("Kokoro", "hexgrad (community)", Category.tts_open, "Apache-2.0",
            open_weights=True, free_tier="free/local", languages="multiple",
            repo="https://huggingface.co/hexgrad/Kokoro-82M",
            tags=("tiny", "high-quality")),
    Service("F5-TTS", "SWivid (community)", Category.tts_open, "MIT (code) / CC-BY-NC (model)",
            voice_cloning=True, open_weights=True, languages="EN/ZH+",
            repo="https://github.com/SWivid/F5-TTS", tags=("flow-matching", "cloning")),
    Service("Parler-TTS", "Hugging Face", Category.tts_open, "Apache-2.0",
            open_weights=True, languages="English",
            repo="https://github.com/huggingface/parler-tts", tags=("controllable", "prompted")),
    Service("Bark", "Suno", Category.tts_open, "MIT",
            open_weights=True, languages="multilingual",
            repo="https://github.com/suno-ai/bark", tags=("generative", "nonspeech")),
    Service("MeloTTS", "MyShell", Category.tts_open, "MIT",
            open_weights=True, free_tier="free/local", languages="EN/ES/FR/ZH/JP/KR",
            repo="https://github.com/myshell-ai/MeloTTS", tags=("fast", "cpu")),
    Service("ChatTTS", "2noise (community)", Category.tts_open, "AGPL-3.0",
            open_weights=True, languages="EN/ZH",
            repo="https://github.com/2noise/ChatTTS", tags=("conversational",)),
    Service("Fish Speech", "Fish Audio", Category.tts_open, "Apache-2.0 (code)",
            voice_cloning=True, open_weights=True, languages="multilingual",
            repo="https://github.com/fishaudio/fish-speech", tags=("cloning",)),
    Service("StyleTTS 2", "community", Category.tts_open, "MIT",
            open_weights=True, languages="English",
            repo="https://github.com/yl4579/StyleTTS2", tags=("diffusion", "human-level")),
    Service("Sesame CSM", "Sesame", Category.tts_open, "Apache-2.0",
            open_weights=True, languages="English",
            repo="https://github.com/SesameAILabs/csm", tags=("conversational", "csm")),
    Service("edge-tts", "rany2 (community)", Category.tts_open, "LGPL-3.0",
            streaming=True, free_tier="free (uses Edge voices)", languages="many",
            repo="https://github.com/rany2/edge-tts", tags=("free", "wrapper")),

    # --- STT APIs (proprietary) ---
    Service("Deepgram Nova", "Deepgram", Category.stt_api, "proprietary",
            streaming=True, free_tier="free credits", languages="36+ languages",
            homepage="https://deepgram.com", tags=("fast", "diarization")),
    Service("AssemblyAI", "AssemblyAI", Category.stt_api, "proprietary",
            streaming=True, free_tier="free credits", languages="multilingual",
            homepage="https://www.assemblyai.com", tags=("audio-intelligence",)),
    Service("Speechmatics", "Speechmatics", Category.stt_api, "proprietary",
            streaming=True, free_tier="free tier", languages="50+ languages",
            homepage="https://www.speechmatics.com", tags=("accuracy", "realtime")),
    Service("Gladia", "Gladia", Category.stt_api, "proprietary",
            streaming=True, free_tier="free tier", languages="100+ languages",
            homepage="https://www.gladia.io", tags=("whisper-based", "realtime")),
    Service("Groq Whisper", "Groq", Category.stt_api, "proprietary",
            free_tier="free tier", languages="multilingual",
            homepage="https://console.groq.com/docs/speech-text",
            tags=("whisper-large-v3", "fast")),
    Service("Amazon Transcribe", "AWS", Category.stt_api, "proprietary",
            streaming=True, free_tier="free tier (12 mo)", languages="many languages",
            homepage="https://aws.amazon.com/transcribe", tags=("aws", "medical")),

    # --- STT open-weight ---
    Service("Whisper", "OpenAI", Category.stt_open, "MIT",
            open_weights=True, free_tier="free/local", languages="99 languages",
            repo="https://github.com/openai/whisper", tags=("asr", "robust")),
    Service("faster-whisper", "SYSTRAN", Category.stt_open, "MIT",
            open_weights=True, free_tier="free/local", languages="99 languages",
            repo="https://github.com/SYSTRAN/faster-whisper", tags=("ctranslate2", "fast")),
    Service("WhisperX", "community", Category.stt_open, "BSD-2-Clause",
            open_weights=True, free_tier="free/local", languages="multilingual",
            repo="https://github.com/m-bain/whisperX", tags=("alignment", "diarization")),
    Service("Distil-Whisper", "Hugging Face", Category.stt_open, "MIT",
            open_weights=True, free_tier="free/local", languages="English (+multi)",
            repo="https://github.com/huggingface/distil-whisper", tags=("fast", "distilled")),
    Service("NVIDIA Parakeet / Canary", "NVIDIA", Category.stt_open, "CC-BY-4.0",
            open_weights=True, free_tier="free/local", languages="EN (+multi for Canary)",
            repo="https://github.com/NVIDIA/NeMo", tags=("nemo", "accurate")),
    Service("Moonshine", "Useful Sensors", Category.stt_open, "MIT",
            open_weights=True, free_tier="free/local", languages="English",
            repo="https://github.com/usefulsensors/moonshine", tags=("edge", "fast")),
    Service("Vosk", "Alpha Cephei", Category.stt_open, "Apache-2.0",
            open_weights=True, free_tier="free/local", languages="20+ languages",
            repo="https://github.com/alphacep/vosk-api", tags=("offline", "lightweight")),

    # --- Realtime / voice-agent platforms ---
    Service("OpenAI Realtime API", "OpenAI", Category.realtime_voice, "proprietary",
            streaming=True, free_tier="paid", languages="multilingual",
            homepage="https://platform.openai.com/docs/guides/realtime",
            tags=("speech-to-speech", "gpt-4o")),
    Service("Pipecat", "Daily (open source)", Category.realtime_voice, "BSD-2-Clause",
            streaming=True, open_weights=False, free_tier="free framework",
            languages="provider-dependent", repo="https://github.com/pipecat-ai/pipecat",
            tags=("framework", "orchestration")),
    Service("LiveKit Agents", "LiveKit", Category.realtime_voice, "Apache-2.0",
            streaming=True, free_tier="open-source + cloud", languages="provider-dependent",
            repo="https://github.com/livekit/agents", tags=("webrtc", "framework")),
    Service("Vapi", "Vapi", Category.realtime_voice, "proprietary",
            streaming=True, free_tier="free credits", languages="multilingual",
            homepage="https://vapi.ai", tags=("phone", "agents")),
    Service("Retell AI", "Retell AI", Category.realtime_voice, "proprietary",
            streaming=True, free_tier="free credits", languages="multilingual",
            homepage="https://www.retellai.com", tags=("phone", "agents")),
]
