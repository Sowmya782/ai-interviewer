import streamlit as st


def initialize_session():
    defaults = {
        "candidate_name": "",
        "job_role": "",
        "uploaded_resume": None,
        "extracted_resume_text": "",
        "resume_analysis": None,
        "interview_difficulty": "Intermediate",
        "total_questions": 10,
        "interview_mode": "Text Interview",
        "generated_questions": [],
        "current_question_index": 0,
        "chat_history": [],
        "candidate_answers": [],
        "individual_evaluations": [],
        "interview_completed": False,
        "final_scorecard": None,
        "video_session_status": "Not initialized",
        "stage": 1,
        "follow_up_pending": False,
        "active_question": "",
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def reset_interview():
    for key in ("candidate_name", "job_role", "uploaded_resume", "extracted_resume_text", "resume_analysis",
                "generated_questions", "chat_history", "candidate_answers", "individual_evaluations",
                "final_scorecard"):
        st.session_state[key] = [] if key in ("generated_questions", "chat_history", "candidate_answers", "individual_evaluations") else None
    st.session_state["candidate_name"] = ""
    st.session_state["job_role"] = ""
    st.session_state["extracted_resume_text"] = ""
    st.session_state["current_question_index"] = 0
    st.session_state["interview_completed"] = False
    st.session_state["stage"] = 1
    st.session_state["follow_up_pending"] = False
    st.session_state["video_session_status"] = "Not initialized"
    st.session_state["active_question"] = ""
