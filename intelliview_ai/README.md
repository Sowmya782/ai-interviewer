# IntelliView AI

IntelliView AI is a Streamlit-based resume-aware AI interview application. It extracts resume content, analyzes it with Groq, generates personalized questions, conducts text or configured video interviews, evaluates answers, and produces a downloadable PDF scorecard.

## Run locally

```powershell
cd intelliview_ai
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
streamlit run app.py
```

Open the local URL displayed by Streamlit (normally `http://localhost:8501`).

## Environment configuration

Required Groq settings:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=a_supported_Groq_chat_completion_model
```

Groq model names are configurable and are not hardcoded as assumed available models.

For Streamlit Community Cloud, add these values under **App → Settings → Secrets**:

```toml
GROQ_API_KEY = "your_groq_api_key"
GROQ_MODEL = "your_supported_model"
BEYOND_PRESENCE_API_KEY = "your_beyond_presence_api_key"
BEYOND_PRESENCE_AVATAR_ID = "your_avatar_id"
BEYOND_PRESENCE_AGENT_ID = "your_agent_id"
```

The app supports local `.env` files through `python-dotenv`.

## Beyond Presence video integration

Beyond Presence uses the official REST API and/or LiveKit plugin. Official documentation:

- https://docs.bey.dev/get-started
- https://docs.bey.dev/get-started/quickstart/managed-agent.md
- https://docs.bey.dev/get-started/quickstart/speech-to-video.md
- https://docs.bey.dev/concepts/api

### Managed Agent embed

1. Create an agent in https://bey.studio.
2. Copy the agent ID.
3. Set `BEYOND_PRESENCE_AGENT_ID` and `BEYOND_PRESENCE_API_KEY`.
4. Select Video Interview.

The app embeds `https://bey.chat/agent/<agent-id>` with camera and microphone permissions. It does not claim that the embed is live if configuration or connection fails.

### LiveKit Speech-to-Video

For a custom LiveKit voice pipeline:

1. Create a LiveKit Cloud project and API key pair.
2. Copy a Beyond Presence avatar ID from Beyond Presence Studio.
3. Configure:

```env
BEYOND_PRESENCE_API_KEY=...
BEYOND_PRESENCE_AVATAR_ID=...
LIVEKIT_URL=wss://your-livekit-server.livekit.cloud
LIVEKIT_API_KEY=...
LIVEKIT_API_SECRET=...
```

4. Install `livekit-agents` and `livekit-plugins-bey`.
5. Deploy an official LiveKit Agents worker containing:

```python
from livekit.plugins import bey

avatar = bey.AvatarSession(avatar_id="your-avatar-id")
await avatar.start(session, room=ctx.room)
```

The plugin must be combined with a LiveKit `AgentSession` containing your STT, Groq-backed LLM, and TTS components. Beyond Presence is not responsible for STT or Groq and does not expose them as a fake in-browser service.

If the avatar is not configured or connection fails, the app switches to a working text fallback.

## Security and privacy

- Resume text remains in Streamlit session state and is not permanently stored by this app.
- API secrets are never rendered in the UI or logs.
- `.env` and Streamlit secrets are excluded from Git.
- Uploads are limited to 5 MB by default.
- Restart clears the current candidate session.

## Deployment

1. Push this folder to GitHub.
2. Create a Streamlit Community Cloud app with `app.py` as the entry file.
3. Set Groq and optional Beyond Presence values in Streamlit Secrets.
4. Confirm the PDF dependencies install successfully.

## Project files

The application includes modular Groq, resume, question, evaluation, Beyond Presence, Streamlit UI, session, and PDF components.
