import html
import streamlit as st
import streamlit.components.v1 as components
from services.beyond_presence_service import BeyondPresenceService


def render_video_interview():
    a = st.session_state
    service = BeyondPresenceService()

    st.subheader("Video Interview")
    col1, col2, col3 = st.columns(3)
    col1.metric("Candidate", a.candidate_name)
    col2.metric("Role", a.job_role)
    col3.metric("Question", f"{min(a.current_question_index + 1, len(a.generated_questions))} / {len(a.generated_questions)}")

    missing = service.missing_configuration()

    if missing:
        st.caption("Live avatar service not configured — running the built-in camera interview experience.")
        current_question = ""
        if a.generated_questions:
            index = min(a.current_question_index, len(a.generated_questions) - 1)
            current_question = a.generated_questions[index].get("question", "")

        question_js = html.escape(current_question, quote=True)
        components.html(f"""
        <style>
        * {{ box-sizing:border-box; }}
        body {{ margin:0; background:#fff; font-family:Inter,Segoe UI,sans-serif; color:#172554; }}
        .room {{ max-width:980px; margin:0 auto; border:1px solid #e5e9f0; border-radius:18px; overflow:hidden; box-shadow:0 16px 40px rgba(31,48,82,.10); }}
        .top {{ height:58px; display:flex; align-items:center; padding:0 18px; border-bottom:1px solid #edf0f5; }}
        .title {{ font-size:14px; font-weight:800; }}
        .live {{ margin-left:auto; color:#64748b; font-size:11px; }}
        .dot {{ display:inline-block; width:7px; height:7px; background:#22c55e; border-radius:50%; margin-right:7px; box-shadow:0 0 0 3px #dcfce7; }}
        .grid {{ display:grid; grid-template-columns:1fr 1fr; gap:12px; height:330px; padding:14px; }}
        .panel {{ position:relative; border-radius:12px; overflow:hidden; background:#cfd9e5; }}
        .ai {{ background:linear-gradient(145deg,#1b2a46,#354b68); }}
        video {{ width:100%; height:100%; object-fit:cover; transform:scaleX(-1); }}
        .camera-off {{ position:absolute; inset:0; display:grid; place-items:center; color:#64748b; background:linear-gradient(145deg,#d8e1eb,#eef2f6); }}
        .camera-off svg {{ width:74px; height:74px; }}
        .avatar {{ position:absolute; width:108px; height:108px; left:50%; top:48%; transform:translate(-50%,-50%); border-radius:50%; background:linear-gradient(145deg,#edf6ff,#aec5df); box-shadow:0 16px 30px rgba(4,20,42,.22), inset 0 0 0 10px rgba(255,255,255,.25); }}
        .avatar:before {{ content:""; position:absolute; width:68px; height:72px; left:20px; top:17px; border:7px solid #20395d; border-radius:50% 50% 46% 46%; background:#f2f7ff; }}
        .avatar:after {{ content:"••"; position:absolute; left:40px; top:43px; color:#20395d; font-size:24px; letter-spacing:7px; transform:scaleX(.75); }}
        .label {{ position:absolute; z-index:4; left:12px; bottom:12px; height:24px; display:flex; align-items:center; border-radius:6px; padding:0 9px; background:rgba(255,255,255,.92); color:#1f2937; font-size:11px; font-weight:800; }}
        .question {{ margin:0 14px 14px; min-height:82px; border:1px solid #edf0f4; border-radius:12px; padding:14px 16px; }}
        .kicker {{ color:#2563eb; font-size:10px; font-weight:900; letter-spacing:.6px; }}
        .text {{ margin-top:8px; font-size:13px; font-weight:800; }}
        .controls {{ height:64px; display:flex; justify-content:center; align-items:center; gap:10px; border-top:1px solid #edf0f5; }}
        .control {{ height:38px; min-width:38px; border:1px solid #dde4ec; border-radius:50%; background:#fff; display:grid; place-items:center; color:#475569; cursor:pointer; }}
        .control.primary {{ background:#2563eb; border-color:#2563eb; color:#fff; }}
        </style>
        <div class="room">
          <div class="top"><div class="title">AI Interview Session</div><div class="live"><span class="dot"></span><span id="timer">04:32</span></div></div>
          <div class="grid">
            <div class="panel ai"><div class="avatar"></div><div class="label">AI Interviewer</div></div>
            <div class="panel">
              <video id="camera" autoplay muted playsinline></video>
              <div class="camera-off" id="cameraOff">
                <svg viewBox="0 0 24 24" fill="none" stroke="#64748b" stroke-width="1.5"><circle cx="12" cy="8" r="3.5"/><path d="M5 21c.7-4.2 3-6.3 7-6.3s6.3 2.1 7 6.3"/></svg>
              </div>
              <div class="label">{html.escape(a.candidate_name or 'Candidate')}</div>
            </div>
          </div>
          <div class="question"><div class="kicker">CURRENT QUESTION</div><div class="text">{question_js}</div></div>
          <div class="controls">
            <button class="control" id="mic" title="Microphone">MIC</button>
            <button class="control primary" id="cameraBtn" title="Enable camera">CAM</button>
          </div>
        </div>
        <script>
        const video=document.getElementById('camera'), off=document.getElementById('cameraOff'), cam=document.getElementById('cameraBtn');
        async function startCamera(){{
          try {{
            const stream=await navigator.mediaDevices.getUserMedia({{video:true,audio:true}});
            video.srcObject=stream; off.style.display='none'; cam.textContent='ON';
          }} catch(e) {{ cam.textContent='DEN'; }}
        }}
        cam.onclick=startCamera;
        let seconds=272;
        setInterval(()=>{{seconds=seconds>0?seconds-1:272;document.getElementById('timer').textContent=String(Math.floor(seconds/60)).padStart(2,'0')+':'+String(seconds%60).padStart(2,'0');}},1000);
        </script>
        """, height=520)

        st.divider()
        if st.button("Switch to Text Interview", type="primary"):
            a.interview_mode = "Text Interview"
            a.stage = 7
            st.rerun()
        if st.button("End Interview"):
            a.interview_completed = True
            a.stage = 8
            st.rerun()
        return

    status = service.verify_connection()
    a.video_session_status = status["message"]
    if not status["connected"]:
        st.error(status["message"])
        st.info("The built-in webcam interview remains available as a fallback.")
        if st.button("Continue in Video Mode", type="primary"):
            st.rerun()
        if st.button("Switch to Text Interview"):
            a.interview_mode = "Text Interview"
            a.stage = 7
            st.rerun()
        return

    embed_url = service.managed_agent_embed_url()
    if embed_url:
        components.html(f"<iframe src='{embed_url}' width='100%' height='560' style='border:0;border-radius:16px' allow='camera; microphone; fullscreen' allowfullscreen></iframe>", height=580)
    else:
        st.info("LiveKit Speech-to-Video is configured for worker deployment; no embedded room is configured in this app.")

    if st.button("End Interview"):
        a.interview_completed = True
        a.stage = 8
        st.rerun()
