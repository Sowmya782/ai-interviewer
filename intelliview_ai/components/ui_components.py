import streamlit as st


def inject_css():
    st.markdown("""
    <style>
    .stApp { background: #F7F9FC; }
    .main .block-container { max-width: 1180px; padding-top: 2rem; padding-bottom: 3rem; }
    [data-testid="stHeader"] { background: rgba(247,249,252,.85); }
    h1,h2,h3 { color:#14213D !important; }
    .hero-card, .card { background:white; border:1px solid #E7ECF5; border-radius:18px; padding:28px; box-shadow:0 10px 30px rgba(20,33,61,.06); }
    .hero-card { text-align:center; background:linear-gradient(135deg,#FFFFFF 0%,#F4F7FF 100%); }
    .brand-mark { color:#635BFF; font-weight:800; letter-spacing:.2px; }
    .tagline { color:#596579; font-size:1.15rem; }
    .feature { background:#FFFFFF; border:1px solid #E7ECF5; border-radius:14px; padding:20px; height:100%; }
    .stButton>button { border-radius:10px; border:1px solid #635BFF; font-weight:700; padding:.55rem 1rem; }
    .stButton>button[kind="primary"] { background:#635BFF; color:white; }
    [data-testid="stMetric"] { background:white; border:1px solid #E7ECF5; border-radius:14px; padding:14px; }
    .chat-bubble-user { background:#635BFF; color:white; border-radius:14px 14px 4px 14px; padding:12px 16px; margin:8px 0 8px 18%; }
    .chat-bubble-ai { background:#EEF2FF; color:#14213D; border-radius:14px 14px 14px 4px; padding:12px 16px; margin:8px 18% 8px 0; }
    </style>
    """, unsafe_allow_html=True)


def page_header(title: str, subtitle: str = ""):
    st.markdown(f"<div class='brand-mark'>INTERVIEWAI</div>", unsafe_allow_html=True)
    st.title(title)
    if subtitle:
        st.caption(subtitle)


def metric_row(items: list[tuple[str, str]]):
    cols = st.columns(len(items))
    for col, (label, value) in zip(cols, items):
        col.metric(label, value)
