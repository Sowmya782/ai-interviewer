import streamlit as st
import plotly.graph_objects as go
from services.evaluation_service import EvaluationService
from services.groq_service import GroqService
from utils.pdf_generator import generate_scorecard_pdf


def render_scorecard(groq: GroqService):
    a = st.session_state
    evaluator = EvaluationService()

    if not a.individual_evaluations:
        st.info("No answer evaluations are available yet.")
        return

    if not a.final_scorecard:
        try:
            feedback = groq.generate_final_feedback(a.candidate_name, a.job_role, a.individual_evaluations, a.resume_analysis or {})
        except Exception:
            feedback = {
                "strengths": evaluator.identify_strengths(a.individual_evaluations),
                "weaknesses": evaluator.identify_weaknesses(a.individual_evaluations),
                "skills_to_improve": ["Practice the role-specific technical topics identified in missed concepts."],
                "topics_to_study": ["Core concepts for the applied role", "Communication and structured problem solving"],
                "recommended_practice_questions": ["Explain a project from requirements to results", "Solve one role-specific technical problem with trade-offs"],
                "next_interview_suggestions": ["Practice aloud", "Structure answers with context, action, and result"],
                "summary": "The candidate completed the interview. Review individual feedback and improve technical depth and clarity.",
            }

        categories = evaluator.calculate_category_scores(a.individual_evaluations)
        overall = evaluator.calculate_overall(a.individual_evaluations)
        from datetime import datetime
        a.final_scorecard = {
            "candidate": {"name": a.candidate_name, "role": a.job_role, "date": datetime.now().strftime("%Y-%m-%d %H:%M"), "mode": a.interview_mode, "total_questions": len(a.candidate_answers)},
            "overall_score": overall,
            "categories": categories,
            "answers": a.candidate_answers,
            "strengths": feedback.get("strengths", evaluator.identify_strengths(a.individual_evaluations)),
            "weaknesses": feedback.get("weaknesses", evaluator.identify_weaknesses(a.individual_evaluations)),
            "skills_to_improve": feedback.get("skills_to_improve", []),
            "topics_to_study": feedback.get("topics_to_study", []),
            "recommended_practice_questions": feedback.get("recommended_practice_questions", []),
            "next_interview_suggestions": feedback.get("next_interview_suggestions", []),
            "summary": feedback.get("summary", ""),
        }

    scorecard = a.final_scorecard
    st.subheader("Final Performance Scorecard")
    st.caption("AI-generated practice assessment — not a guaranteed hiring decision.")

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Candidate", scorecard["candidate"]["name"])
    c2.metric("Applied Role", scorecard["candidate"]["role"])
    c3.metric("Overall Score", f"{scorecard['overall_score']:.1f} / 100")
    c4.metric("Completed", f"{len(scorecard['answers'])} questions")

    left, right = st.columns([1, 1])
    with left:
        fig = go.Figure(go.Bar(x=list(scorecard["categories"].values()), y=list(scorecard["categories"].keys()), orientation="h", marker_color="#635BFF"))
        fig.update_layout(height=340, xaxis_range=[0, 100], margin=dict(l=20, r=20, t=20, b=20), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig, use_container_width=True)
    with right:
        st.markdown("### Overall Performance")
        st.progress(min(max(scorecard["overall_score"] / 100, 0), 1))
        st.write(scorecard["summary"])

    st.markdown("### Strengths")
    st.write("\n".join(f"• {item}" for item in scorecard["strengths"]))
    st.markdown("### Areas for Improvement")
    st.write("\n".join(f"• {item}" for item in scorecard["weaknesses"]))

    st.markdown("### Personalized Improvement Plan")
    plan = {
        "Skills to improve": scorecard["skills_to_improve"],
        "Topics to study": scorecard["topics_to_study"],
        "Recommended practice questions": scorecard["recommended_practice_questions"],
        "Next interview suggestions": scorecard["next_interview_suggestions"],
    }
    for title, items in plan.items():
        with st.expander(title):
            st.write("\n".join(f"• {item}" for item in items))

    st.markdown("### Individual Question Analysis")
    for i, answer in enumerate(scorecard["answers"], 1):
        ev = answer["evaluation"]
        with st.expander(f"Question {i}: {answer['question']}"):
            st.markdown(f"**Candidate answer:** {answer['answer']}")
            st.metric("Evaluation score", f"{ev.get('average_10', 0):.1f} / 10")
            st.markdown("**What the candidate did well:**")
            st.write("\n".join(f"• {x}" for x in ev.get("positive_observations", [])) or "Not identified")
            st.markdown("**What was missing:**")
            st.write("\n".join(f"• {x}" for x in ev.get("missing_concepts", [])) or "None identified")
            st.markdown("**Suggested better approach:**")
            st.write(ev.get("suggested_better_approach", "Structure the answer clearly and explain your reasoning."))

    pdf_bytes = generate_scorecard_pdf(scorecard)
    c1, c2 = st.columns(2)
    c1.download_button("Download Scorecard as PDF", data=pdf_bytes, file_name="intelliview_scorecard.pdf", mime="application/pdf", type="primary")
    if c2.button("Restart Interview"):
        from utils.session_manager import reset_interview
        reset_interview()
        st.rerun()
