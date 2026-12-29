import re
from typing import Iterable


class QuestionService:
    CATEGORIES = {"resume", "technical", "project", "role", "problem-solving", "behavioral"}

    def normalize_questions(self, raw_questions: Iterable[dict], count: int) -> list[dict]:
        normalized = []
        seen = set()
        for item in raw_questions:
            question = str(item.get("question", "")).strip()
            if not question:
                continue
            key = re.sub(r"[^a-z0-9]+", "", question.lower())
            if key in seen:
                continue
            seen.add(key)
            category = str(item.get("category", "technical")).lower()
            if category not in self.CATEGORIES:
                category = "technical"
            normalized.append({
                "question": question,
                "category": category,
                "difficulty": str(item.get("difficulty", "Intermediate")),
            })
            if len(normalized) == count:
                break
        return normalized

    def add_follow_up(self, follow_up: str, scheduled_questions: list[dict], current_index: int) -> dict:
        return {
            "question": follow_up,
            "category": "follow-up",
            "difficulty": "Adaptive",
            "is_follow_up": True,
        }
