import requests
from config import SETTINGS


class BeyondPresenceService:
    def __init__(self):
        self.api_key = SETTINGS.beyond_api_key
        self.avatar_id = SETTINGS.beyond_avatar_id
        self.agent_id = SETTINGS.beyond_agent_id
        self.api_base = SETTINGS.beyond_api_base.rstrip("/")

    def missing_configuration(self) -> list[str]:
        missing = []
        placeholder_keys = {"your_api_key", "your_beyond_presence_api_key", "your_avatar_id", "your_agent_id"}
        if not self.api_key or str(self.api_key).strip().lower() in placeholder_keys:
            missing.append("BEYOND_PRESENCE_API_KEY")
        has_real_identity = any([
            self.avatar_id and str(self.avatar_id).strip().lower() not in placeholder_keys,
            self.agent_id and str(self.agent_id).strip().lower() not in placeholder_keys,
        ])
        if not has_real_identity:
            missing.append("BEYOND_PRESENCE_AVATAR_ID or BEYOND_PRESENCE_AGENT_ID")
        return missing

    def verify_connection(self) -> dict:
        missing = self.missing_configuration()
        if missing:
            return {"connected": False, "message": "Missing: " + ", ".join(missing)}
        try:
            response = requests.get(
                f"{self.api_base}/avatars",
                headers={"x-api-key": self.api_key},
                timeout=12,
            )
            if response.status_code >= 400:
                return {"connected": False, "message": f"Beyond Presence rejected the connection ({response.status_code})."}
            response.raise_for_status()
            return {"connected": True, "message": "Beyond Presence API credentials verified."}
        except requests.RequestException:
            return {"connected": False, "message": "Could not reach Beyond Presence. Check network and API configuration."}

    def managed_agent_embed_url(self) -> str | None:
        if not self.agent_id:
            return None
        return f"https://bey.chat/agent/{self.agent_id}"

    def livekit_status(self) -> dict:
        required = [SETTINGS.livekit_url, SETTINGS.livekit_api_key, SETTINGS.livekit_api_secret]
        if not all(required):
            return {"ready": False, "message": "LiveKit credentials are required for Speech-to-Video mode."}
        if not self.avatar_id:
            return {"ready": False, "message": "BEYOND_PRESENCE_AVATAR_ID is required."}
        return {"ready": True, "message": "LiveKit and Beyond Presence configuration is present."}

    def cleanup(self):
        return None
