import streamlit as st

from config import missing_groq_config
from components.ui_components import inject_css, page_header, metric_row
from components.chatbot import render_chatbot
from components.video_interview import render_video_interview
from components.scorecard import render_scorecard
from services.groq_service import GroqService
from services.resume_service import ResumeService
from services.question_service import QuestionService
from utils.session_manager import initialize_session, reset_interview
from utils.validators import validate_candidate
from config import SETTINGS


st.set_page_config(page_title="InterviewAI", page_icon="🎯", layout="wide", initial_sidebar_state="expanded")
initialize_session()

inject_css()

def groq_or_error():
    missing = missing_groq_config()
    if missing:
        st.error("Groq is not configured. Set " + ", ".join(missing) + " in environment variables or Streamlit Secrets.")
        return None
    try:
        return GroqService()
    except Exception:
        st.error("Groq could not be initialized. Check your API key and model configuration.")
        return None

if st.session_state.stage == 1:
    st.markdown("""
    <style>
    :root { --brand:#2563EB; --navy:#172554; }
    .block-container { width:min(1180px, calc(100vw - 56px)) !important; }
    .landing-nav-wrap { border-bottom:1px solid #EEF1F5; }
    .landing-nav-wrap [data-testid="stHorizontalBlock"] {
        min-height:78px;
        align-items:center;
        margin:0 !important;
    }
    .landing-logo { font-size:20px; letter-spacing:-.35px; }
    .logo-icon {
        width:36px; height:36px; border-radius:10px;
        background:linear-gradient(145deg,#3478FF,#1D4ED8);
        box-shadow:0 7px 16px rgba(37,99,235,.20);
    }
    .landing-links { width:100%; gap:34px; font-size:13px; }
    .landing-nav-wrap [data-testid="column"] { align-items:center; }
    .landing-nav-wrap .stButton>button {
        height:42px; min-height:42px; padding:0 19px;
        border-radius:8px; font-weight:700;
        box-shadow:none;
    }
    .landing-nav-wrap [data-testid="column"]:nth-child(3) [data-testid="stHorizontalBlock"] { justify-content:flex-end; }
    .hero-wrap, [data-testid="stHorizontalBlock"]:has(.hero-copy) { padding-top:26px; }
    [data-testid="stHorizontalBlock"]:has(.hero-copy) {
        min-height:620px;
        align-items:center;
    }
    .hero-copy { padding-right:48px; }
    .hero-badge { height:34px; padding:0 13px; font-size:10.5px; }
    .hero-title { font-size:62px; line-height:1.01; letter-spacing:-4.1px; margin:25px 0 21px; }
    .hero-description { max-width:505px; font-size:15.5px; line-height:1.72; margin-bottom:25px; }
    .hero-cta-row { margin-top:0; }
    .hero-copy [data-testid="stHorizontalBlock"] { gap:10px !important; }
    .hero-copy [data-testid="stColumn"] { width:auto !important; flex:0 0 auto !important; }
    .hero-copy [data-testid="stColumn"]:first-child { min-width:170px; }
    .hero-copy [data-testid="stColumn"]:last-child { min-width:118px; }
    .hero-copy .stButton>button { height:48px; min-height:48px; font-size:13.5px; }
    .hero-copy .stButton>button[kind="primary"] { min-width:170px; }
    .hero-copy .stButton>button[kind="primary"]::after { content:"→"; margin-left:9px; font-size:16px; }
    .hero-note { margin-top:16px; }
    .interview-preview-shell { max-width:544px; margin-left:auto; margin-right:8px; }
    .interview-window {
        border-radius:16px;
        padding:12px 15px 13px;
        box-shadow:0 20px 44px rgba(31,48,82,.12), 0 2px 8px rgba(31,48,82,.04);
    }
    .preview-top { height:43px; }
    .traffic-lights { gap:6px; margin-right:14px; }
    .traffic-lights i { width:6px; height:6px; }
    .preview-title { font-size:11.5px; }
    .preview-timer { font-size:9.5px; }
    .video-grid { height:198px; gap:10px; }
    .ai-panel { background:linear-gradient(145deg,#1C2C4C,#354B69); }
    .candidate-panel { background:linear-gradient(145deg,#CDD7E2,#EDF2F7); }
    .ai-orb {
        width:82px; height:82px; top:47%;
        background:linear-gradient(145deg,#EAF4FF,#A8BFE0);
        box-shadow:0 14px 28px rgba(5,20,42,.22), inset 0 0 0 8px rgba(255,255,255,.28);
    }
    .ai-head { width:50px; height:54px; border-width:5px; }
    .ai-head:before,.ai-head:after { width:7px; height:7px; top:25px; }
    .ai-head:before { left:10px }.ai-head:after { right:10px }
    .candidate-head { width:52px; height:52px; top:31%; }
    .candidate-body { width:108px; height:68px; }
    .panel-label { height:17px; bottom:8px; border-radius:4px; font-size:7.5px; }
    .question-box { height:76px; margin-top:9px; padding:11px 12px; }
    .question-label { font-size:8.5px; }
    .question-text { font-size:10.5px; margin-top:7px; min-height:15px; }
    .question-text.typing::after { content:""; display:inline-block; width:1.5px; height:13px; margin-left:2px; vertical-align:-2px; background:#2563EB; animation:blink .72s step-end infinite; }
    @keyframes blink { 50% { opacity:0; } }
    .progress-row { height:31px; }
    .score-card { width:138px; height:78px; right:-10px; bottom:-31px; padding:15px 15px; }
    .score-value { font-size:22px; }
    @media (max-width:900px) {
        .hero-copy { padding-right:0; }
        [data-testid="stHorizontalBlock"]:has(.hero-copy) { min-height:auto; padding:48px 0 70px; }
        .interview-preview-shell { max-width:590px; margin:0 auto; }
    }
    @media (max-width:600px) {
        .block-container { width:calc(100vw - 32px) !important; }
        .landing-nav-wrap [data-testid="column"]:last-child { display:none; }
        .hero-title { font-size:44px; }
        .interview-preview-shell { max-width:none; }
        .video-grid { height:170px; }
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown('<div class="landing-nav-wrap">', unsafe_allow_html=True)
    nav_logo, nav_links, nav_actions = st.columns([2.2, 5.2, 2.6], gap="small")
    with nav_logo:
        st.markdown('<div class="landing-logo"><div class="logo-icon"><svg viewBox="0 0 24 24" fill="none"><rect x="5" y="6" width="14" height="12" rx="3" fill="white"/><circle cx="9" cy="11" r="1.2" fill="#2563EB"/><circle cx="15" cy="11" r="1.2" fill="#2563EB"/><path d="M9.5 15c1.5 1.1 3.5 1.1 5 0" stroke="#2563EB" stroke-width="1.3" stroke-linecap="round"/><path d="M12 3v3M8.5 3.5h7" stroke="white" stroke-width="1.5" stroke-linecap="round"/></svg></div><span>AI Interviewer</span></div>', unsafe_allow_html=True)
    with nav_links:
        st.markdown('<div class="landing-links"><span>Home</span><span>How It Works</span><span>Features</span><span>Why AI Interviewer</span></div>', unsafe_allow_html=True)
    with nav_actions:
        login_col, demo_col = st.columns(2, gap="small")
        with login_col:
            if st.button("Log In", key="landing_login"):
                st.session_state.stage = 2
                st.rerun()
        with demo_col:
            if st.button("Try Demo", type="primary", key="landing_demo_nav"):
                st.session_state.stage = 2
                st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

    hero_left, hero_right = st.columns([44, 56], gap="large")
    with hero_left:
        st.markdown('<div class="hero-copy">', unsafe_allow_html=True)
        st.markdown('<div class="hero-badge"><span class="hero-badge-dot"></span>AI-POWERED MOCK INTERVIEWS</div>', unsafe_allow_html=True)
        st.markdown('<h1 class="hero-title">Your Next<br>Opportunity<br>Starts With <span>One<br>Interview.</span></h1>', unsafe_allow_html=True)
        st.markdown('<p class="hero-description">Practice smarter, prepare better, and discover what you’re missing. AI Interviewer conducts personalized mock interviews based on your resume and target job role, then delivers actionable feedback to help you become job-ready.</p>', unsafe_allow_html=True)
        cta_left, cta_right = st.columns([1.25, .75], gap="small")
        with cta_left:
            if st.button("Create Your Account", type="primary", key="landing_create"):
                st.session_state.stage = 2
                st.rerun()
        with cta_right:
            if st.button("Try Demo", key="landing_demo"):
                st.session_state.stage = 2
                st.rerun()
        st.markdown('<div class="hero-note">5-minute AI-powered interviews. Personalized feedback. A clearer path to your dream job.</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with hero_right:
        st.markdown('<div class="interview-preview-shell">', unsafe_allow_html=True)
        st.markdown("""
        <div class="interview-window">
          <div class="preview-top">
            <div class="traffic-lights"><i></i><i></i><i></div>
            <div class="preview-title">AI Interview Session</div>
            <div class="preview-timer" id="previewTimer">04:32</div>
          </div>
          <div class="video-grid">
            <div class="video-panel ai-panel">
              <div class="ai-orb"><div class="ai-head"></div></div>
              <div class="panel-label">AI Interviewer</div>
            </div>
            <div class="video-panel candidate-panel">
              <div class="candidate-head"></div>
              <div class="candidate-body"></div>
              <div class="panel-label">Candidate</div>
            </div>
          </div>
          <div class="question-box">
            <div class="question-label">QUESTION 2 OF 5</div>
            <div class="question-text typing" id="typingQuestion"></div>
          </div>
          <div class="progress-row"><span class="progress-dot"></span>Interview in progress</div>
        </div>
        <div class="score-card"><div class="score-label">Overall Score</div><div class="score-value">85/100</div></div>
        """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown("""
        <script>
        (function(){
          const el = document.getElementById('typingQuestion');
          if (!el) return;
          const text = "Tell me about a challenging project you've worked on.";
          let i = 0;
          function typeNext(){
            if (i <= text.length) {
              el.textContent = text.slice(0, i++);
              setTimeout(typeNext, i < 38 ? 38 : 28);
            }
          }
          el.textContent = '';
          setTimeout(typeNext, 700);
        })();
        (function(){
          const timer = document.getElementById('previewTimer');
          if (!timer) return;
          let seconds = 272;
          setInterval(function(){
            seconds = seconds > 0 ? seconds - 1 : 272;
            const m = String(Math.floor(seconds / 60)).padStart(2,'0');
            const s = String(seconds % 60).padStart(2,'0');
            timer.textContent = m + ':' + s;
          }, 1000);
        })();
        </script>
        """, unsafe_allow_html=True)

else:
    with st.sidebar:
        st.markdown("## InterviewAI")
        st.caption("AI-powered interview preparation")
        stages = ["Welcome", "Candidate", "Resume", "Analysis", "Setup", "Interview", "Scorecard"]
        stage = st.session_state.stage
        sidebar_stage = min(max(stage - 1, 0), len(stages) - 1)
        st.progress((sidebar_stage + 1) / len(stages))
        for i, name in enumerate(stages, 1):
            marker = "✅" if i < stage else ("●" if i == stage else "○")
            st.write(f"{marker} {name}")
        st.divider()
        if st.button("Restart Session"):
            reset_interview()
            st.rerun()


if False:
    st.markdown("<div class='hero-card'>", unsafe_allow_html=True)
    st.markdown("# InterviewAI")
    st.markdown("### Your Personal AI Interview Partner")
    st.markdown("<p class='tagline'>Practice smarter. Prepare better. Get interview-ready with AI.</p>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)
    st.write("")
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("<div class='feature'><h3>📝 Text Interview</h3><p>Practice resume-based and role-specific questions through a conversational AI interviewer.</p></div>", unsafe_allow_html=True)
    with c2:
        st.markdown("<div class='feature'><h3>🎥 Video Interview</h3><p>Use a configured Beyond Presence avatar for a real-time conversational video experience.</p></div>", unsafe_allow_html=True)
    st.write("")
    _, center, _ = st.columns([1, 1, 1])
    if center.button("Start Interview", type="primary", use_container_width=True):
        st.session_state.stage = 2
        st.rerun()

elif st.session_state.stage == 2:
    page_header("Candidate Information", "Tell us who you are and what role you are targeting.")
    with st.form("candidate_form"):
        name = st.text_input("Full Name", value=st.session_state.candidate_name, placeholder="Alex Morgan")
        role = st.text_input("Job Role Applying For", value=st.session_state.job_role, placeholder="Python Developer")
        submitted = st.form_submit_button("Continue", type="primary")
    if submitted:
        valid, message = validate_candidate(name, role)
        if not valid:
            st.warning(message)
        else:
            st.session_state.candidate_name = name.strip()
            st.session_state.job_role = role.strip()
            st.session_state.stage = 3
            st.rerun()

elif st.session_state.stage == 3:
    page_header("Upload Your Resume", "Upload a PDF, DOCX, or TXT resume for personalized analysis.")
    resume_service = ResumeService(SETTINGS.max_upload_mb)
    uploaded = st.file_uploader("Resume", type=["pdf", "docx", "txt"])
    if uploaded:
        valid, message = resume_service.validate_file(uploaded.name, uploaded.size)
        if not valid:
            st.error(message)
        else:
            st.session_state.uploaded_resume = uploaded
            st.success(f"Uploaded: {uploaded.name}")
            try:
                text = resume_service.extract_text(uploaded, uploaded.name)
                st.session_state.extracted_resume_text = text
                with st.expander("Resume Preview"):
                    st.text(text[:5000])
            except ValueError as exc:
                st.error(str(exc))

    if st.button("Back"):
        st.session_state.stage = 2
        st.rerun()
    if st.session_state.extracted_resume_text:
        if st.button("Analyze Resume", type="primary"):
            groq = groq_or_error()
            if groq:
                with st.spinner("Analyzing your resume and the applied role..."):
                    try:
                        analysis = groq.analyze_resume(st.session_state.extracted_resume_text, st.session_state.job_role)
                        st.session_state.resume_analysis = analysis
                        st.session_state.stage = 4
                        st.rerun()
                    except Exception:
                        st.error("Resume analysis failed. Please verify your Groq configuration and try again.")

elif st.session_state.stage == 4:
    page_header("AI Resume Analysis")
    analysis = st.session_state.resume_analysis
    if not analysis:
        st.session_state.stage = 3
        st.rerun()

    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.write(analysis.get("candidate_summary", "Summary unavailable."))
    st.markdown("</div>", unsafe_allow_html=True)
    metric_row([
        ("Experience", str(analysis.get("experience", "Not specified"))),
        ("Education", str(analysis.get("education", "Not specified"))),
        ("Job Role", str(analysis.get("job_role", st.session_state.job_role))),
    ])
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("### Technical Profile")
        st.write("**Languages:** " + (", ".join(analysis.get("programming_languages", [])) or "Not identified"))
        st.write("**Skills:** " + (", ".join(analysis.get("technical_skills", [])) or "Not identified"))
        st.write("**Frameworks & Tools:** " + (", ".join(analysis.get("frameworks", [])) or "Not identified"))
        st.write("**Projects:** " + (", ".join(analysis.get("projects", [])) or "Not identified"))
    with c2:
        st.markdown("### Strengths and Gaps")
        st.write("**Strengths:** " + (", ".join(analysis.get("strengths", [])) or "Not identified"))
        st.write("**Potential skill gaps:** " + (", ".join(analysis.get("skill_gaps", [])) or "Not identified"))
        st.write("**Certifications:** " + (", ".join(analysis.get("certifications", [])) or "Not identified"))

    if st.button("Configure Interview", type="primary"):
        st.session_state.stage = 5
        st.rerun()

elif st.session_state.stage == 5:
    page_header("Interview Configuration", "Your personalized interview is ready!")
    c1, c2, c3 = st.columns(3)
    c1.metric("Candidate", st.session_state.candidate_name)
    c2.metric("Applied Role", st.session_state.job_role)
    c3.metric("Difficulty", st.session_state.interview_difficulty)

    difficulty = st.select_slider("Interview difficulty", options=["Beginner", "Intermediate", "Advanced"], value=st.session_state.interview_difficulty)
    count = st.radio("Number of questions", [5, 10, 15], index=[5, 10, 15].index(st.session_state.total_questions), horizontal=True)
    mode = st.radio("Interview mode", ["Text Interview", "Video Interview"], index=0 if st.session_state.interview_mode == "Text Interview" else 1, horizontal=True)

    if st.button("Generate Personalized Questions", type="primary"):
        groq = groq_or_error()
        if groq:
            st.session_state.interview_difficulty = difficulty
            st.session_state.total_questions = count
            st.session_state.interview_mode = mode
            with st.spinner("Generating a role-specific interview question set..."):
                try:
                    raw = groq.generate_questions(st.session_state.resume_analysis, st.session_state.job_role, difficulty, count)
                    questions = QuestionService().normalize_questions(raw, count)
                    if len(questions) < count:
                        st.error("Groq did not return enough unique questions. Please try again.")
                    else:
                        st.session_state.generated_questions = questions
                        st.session_state.current_question_index = 0
                        st.session_state.chat_history = []
                        st.session_state.candidate_answers = []
                        st.session_state.individual_evaluations = []
                        st.session_state.interview_completed = False
                        st.session_state.final_scorecard = None
                        st.session_state.stage = 7
                        st.rerun()
                except Exception:
                    st.error("Question generation failed. Check your Groq key, model name, and network connection.")

elif st.session_state.stage == 7:
    groq = groq_or_error()
    if st.session_state.interview_mode == "Text Interview":
        if groq:
            render_chatbot(groq)
    else:
        render_video_interview()

elif st.session_state.stage == 8:
    groq = groq_or_error()
    if groq:
        render_scorecard(groq)
