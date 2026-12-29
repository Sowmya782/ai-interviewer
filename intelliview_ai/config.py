import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


def _secret(name: str, default: str = "") -> str:
    try:
        import streamlit as st
        if hasattr(st, "secrets") and name in st.secrets:
            return str(st.secrets[name])
    except Exception:
        pass
    return os.getenv(name, default)


@dataclass(frozen=True)
class Settings:
    groq_api_key: str = _secret("GROQ_API_KEY")
    groq_model: str = _secret("GROQ_MODEL", "openai/gpt-oss-20b")
    beyond_api_key: str = _secret("BEYOND_PRESENCE_API_KEY") or _secret("BEY_API_KEY")
    beyond_avatar_id: str = _secret("BEYOND_PRESENCE_AVATAR_ID") or _secret("BEY_AVATAR_ID")
    beyond_agent_id: str = _secret("BEYOND_PRESENCE_AGENT_ID")
    beyond_api_base: str = _secret("BEYOND_PRESENCE_API_BASE", "https://api.bey.dev/v1")
    livekit_url: str = _secret("LIVEKIT_URL")
    livekit_api_key: str = _secret("LIVEKIT_API_KEY")
    livekit_api_secret: str = _secret("LIVEKIT_API_SECRET")
    max_upload_mb: int = int(_secret("MAX_UPLOAD_MB", "5") or "5")


SETTINGS = Settings()


def missing_groq_config() -> list[str]:
    missing = []
    if not SETTINGS.groq_api_key:
        missing.append("GROQ_API_KEY")
    if not SETTINGS.groq_model:
        missing.append("GROQ_MODEL")
    return missing


def missing_beyond_config() -> list[str]:
    missing = []
    if not SETTINGS.beyond_api_key:
        missing.append("BEYOND_PRESENCE_API_KEY")
    if not SETTINGS.beyond_avatar_id and not SETTINGS.beyond_agent_id:
        missing.append("BEYOND_PRESENCE_AVATAR_ID or BEYOND_PRESENCE_AGENT_ID")
    return missing
