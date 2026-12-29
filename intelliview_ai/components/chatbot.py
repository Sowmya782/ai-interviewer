import streamlit as st
from services.groq_service import GroqService
from services.evaluation_service import EvaluationService
from services.question_service import QuestionService
from utils.validators import validate_answer


def render_chatbot(groq: GroqService):
    st.subheader("AI Interviewer")
    a = st.session_state
    total = len(a.generated_questions)

    if not a.generated_questions:
        st.error("No questions have been generated. Return to interview configuration.")
        return

    if not a.chat_history:
        first = a.generated_questions[0]["question"]
        intro = "Hello! Welcome to InterviewAI. I will be conducting your interview today. Let's begin."
        a.chat_history = [{"role": "assistant", "content": intro}, {"role": "assistant", "content": first}]
        a.active_question = first

    col1, col2, col3 = st.columns(3)
    col1.metric("Candidate", a.candidate_name)
    col2.metric("Role", a.job_role)
    col3.metric("Question", f"{min(a.current_question_index + 1, total)} / {total}")
    progress = (a.current_question_index + (1 if a.interview_completed else 0)) / total
    st.progress(min(max(progress, 0.0), 1.0))

    for message in a.chat_history:
        role = "user" if message["role"] == "user" else "assistant"
        bubble = "chat-bubble-user" if role == "user" else "chat-bubble-ai"
        label = "You" if role == "user" else "AI Interviewer"
        st.markdown(f"<div class='{bubble}'><b>{label}</b><br>{message['content']}</div>", unsafe_allow_html=True)

    if a.interview_completed:
        st.success("Interview complete! Your scorecard is ready.")
        if st.button("View Scorecard", type="primary"):
            a.stage = 8
            st.rerun()
        return

    answer = st.chat_input("Type your answer here...")
    if answer:
        valid, message = validate_answer(answer)
        if not valid:
            st.warning(message)
            return

        active_question = a.active_question
        a.chat_history.append({"role": "user", "content": answer})

        try:
            evaluation = groq.evaluate_answer(active_question, answer, a.job_role)
        except Exception as exc:
            st.error("Answer evaluation could not be completed. Your answer was saved. Please try again shortly.")
            return

        evaluation = EvaluationService().normalize_evaluation(evaluation)
        values = [evaluation[k] for k in ("technical_accuracy", "relevance", "clarity", "problem_solving", "communication")]
        evaluation["average_10"] = round(sum(values) / 5, 1)
        a.candidate_answers.append({"question": active_question, "answer": answer, "evaluation": evaluation})
        a.individual_evaluations.append(evaluation)

        if not a.follow_up_pending:
            try:
                decision = groq.decide_follow_up(active_question, answer, a.chat_history, True)
            except Exception:
                decision = {"should_follow_up": False, "follow_up_question": ""}
            follow_up = decision.get("follow_up_question", "") if isinstance(decision, dict) else ""
            if isinstance(decision, dict) and decision.get("should_follow_up") and follow_up:
                a.follow_up_pending = True
                a.active_question = follow_up
                a.chat_history.append({"role": "assistant", "content": follow_up})
                st.rerun()

        a.follow_up_pending = False
        a.current_question_index += 1

        if a.current_question_index >= total:
            a.interview_completed = True
            a.chat_history.append({"role": "assistant", "content": "Thank you. You have completed the interview. Your performance scorecard is ready."})
        else:
            next_question = a.generated_questions[a.current_question_index]["question"]
            a.active_question = next_question
            a.chat_history.append({"role": "assistant", "content": next_question})
        st.rerun()
