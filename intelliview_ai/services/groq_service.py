import json
import re
from typing import Any
from groq import Groq
from config import SETTINGS


class GroqService:
    def __init__(self):
        if not SETTINGS.groq_api_key:
            raise ValueError("GROQ_API_KEY is not configured")
        self.client = Groq(api_key=SETTINGS.groq_api_key)
        self.model = SETTINGS.groq_model

    def _chat(self, system: str, user: str, temperature: float = 0.3, max_tokens: int = 1800, json_mode: bool = False) -> str:
        response_options = {"response_format": {"type": "json_object"}} if json_mode else {}
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "system", "content": system}, {"role": "user", "content": user}],
            temperature=temperature,
            max_tokens=max_tokens,
            **response_options,
        )
        return response.choices[0].message.content or ""

    def _json(self, text: str) -> Any:
        text = text.strip()
        match = re.search(r"```(?:json)?\s*(.*?)\s*```", text, re.DOTALL | re.IGNORECASE)
        if match:
            text = match.group(1)
        try:
            return json.loads(text)
        except json.JSONDecodeError:
            start = text.find("{")
            end = text.rfind("}")
            if start >= 0 and end > start:
                return json.loads(text[start:end + 1])
            start = text.find("[")
            end = text.rfind("]")
            if start >= 0 and end > start:
                return json.loads(text[start:end + 1])
            raise ValueError("The AI response was not valid JSON")

    def analyze_resume(self, resume_text: str, job_role: str) -> dict:
        system = "You are an expert technical recruiter. Return only a valid JSON object. Never invent experience or achievements."
        user = f"""Analyze this resume for the role '{job_role}'.
Resume:
{resume_text[:12000]}

Return this exact JSON structure:
{{
  "candidate_summary": "string",
  "technical_skills": ["string"],
  "programming_languages": ["string"],
  "frameworks": ["string"],
  "education": "string",
  "experience": "string",
  "projects": ["string"],
  "certifications": ["string"],
  "strengths": ["string"],
  "skill_gaps": ["string"],
  "job_role": "{job_role}"
}}"""
        return self._json(self._chat(system, user, 0.2, 2200, json_mode=True))

    def generate_questions(self, analysis: dict, job_role: str, difficulty: str, count: int) -> list[dict]:
        system = "You are a professional interviewer. Generate relevant, unique questions. Return only valid JSON."
        user = f"""Create {count} personalized interview questions for role '{job_role}' at {difficulty} difficulty.
Resume analysis: {json.dumps(analysis, ensure_ascii=False)}

Mix resume-based, technical, project, role-specific, problem-solving, and behavioral questions.
Questions must become progressively harder. Return a JSON array of objects:
[{{"question":"...","category":"resume|technical|project|role|problem-solving|behavioral","difficulty":"..."}}]
Do not include answers or reveal expected solutions."""
        data = self._json(self._chat(system, user, 0.4, 2600, json_mode=True))
        if not isinstance(data, list):
            raise ValueError("Invalid question response")
        return data[:count]

    def chatbot_response(self, question: str, answer: str, history: list[dict], analysis: dict) -> str:
        system = "You are a professional interview moderator. Be concise, conversational, and constructive. Do not reveal hidden answers."
        history_text = "\n".join(f"{m.get('role')}: {m.get('content')}" for m in history[-12:] if m.get('content'))
        user = f"Current question: {question}\nCandidate answer: {answer}\nResume context: {json.dumps(analysis, ensure_ascii=False)}\nConversation:\n{history_text}"
        return self._chat(system, user, 0.5, 500)

    def decide_follow_up(self, question: str, answer: str, history: list[dict], allow_follow_up: bool = True) -> dict:
        system = "Determine whether a concise follow-up would improve the interview. Return only valid JSON."
        user = f"Question: {question}\nAnswer: {answer}\nShould follow up: {allow_follow_up}\nReturn {{\"should_follow_up\":true|false,\"follow_up_question\":\"...\"}}"
        return self._json(self._chat(system, user, 0.2, 400, json_mode=True))

    def evaluate_answer(self, question: str, answer: str, job_role: str) -> dict:
        system = "You are a fair technical interviewer. Score only the candidate's answer. Return only valid JSON."
        user = f"""Role: {job_role}
Question: {question}
Candidate answer: {answer}

Return:
{{
 "technical_accuracy":0-10,
 "relevance":0-10,
 "clarity":0-10,
 "problem_solving":0-10,
 "communication":0-10,
 "positive_observations":["..."],
 "missing_concepts":["..."],
 "improvement_areas":["..."],
 "feedback":"...",
 "suggested_better_approach":"..."
}}
Use integers and be constructive."""
        return self._json(self._chat(system, user, 0.1, 1400, json_mode=True))

    def generate_final_feedback(self, candidate_name: str, job_role: str, evaluations: list[dict], resume_analysis: dict) -> dict:
        system = "You are an expert interview coach. Produce practical feedback and only valid JSON."
        user = f"""Candidate: {candidate_name}
Role: {job_role}
Resume analysis: {json.dumps(resume_analysis, ensure_ascii=False)}
Question evaluations: {json.dumps(evaluations, ensure_ascii=False)}

Return:
{{
 "strengths":["..."],
 "weaknesses":["..."],
 "skills_to_improve":["..."],
 "topics_to_study":["..."],
 "recommended_practice_questions":["..."],
 "next_interview_suggestions":["..."],
 "summary":"..."
}}"""
        return self._json(self._chat(system, user, 0.3, 1600, json_mode=True))
