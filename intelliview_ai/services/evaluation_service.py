from typing import Iterable


class EvaluationService:
    @staticmethod
    def clamp_score(value) -> float:
        try:
            return max(0.0, min(10.0, float(value)))
        except (TypeError, ValueError):
            return 0.0

    def normalize_evaluation(self, evaluation: dict) -> dict:
        for key in ("technical_accuracy", "relevance", "clarity", "problem_solving", "communication"):
            evaluation[key] = self.clamp_score(evaluation.get(key, 0))
        for key in ("positive_observations", "missing_concepts", "improvement_areas"):
            if not isinstance(evaluation.get(key), list):
                evaluation[key] = []
        evaluation.setdefault("feedback", "Keep practicing and explain your reasoning clearly.")
        evaluation.setdefault("suggested_better_approach", "Structure the answer and justify the key trade-offs.")
        return evaluation

    def calculate_category_scores(self, evaluations: Iterable[dict]) -> dict:
        evaluations = list(evaluations)
        if not evaluations:
            return {
                "Technical Knowledge": 0.0,
                "Communication": 0.0,
                "Problem Solving": 0.0,
                "Answer Relevance": 0.0,
                "Conceptual Understanding": 0.0,
            }

        def average(key):
            values = [float(item.get(key, 0)) for item in evaluations]
            return round((sum(values) / len(values)) * 10, 1)

        return {
            "Technical Knowledge": average("technical_accuracy"),
            "Communication": average("communication"),
            "Problem Solving": average("problem_solving"),
            "Answer Relevance": average("relevance"),
            "Conceptual Understanding": average("clarity"),
        }

    def calculate_overall(self, evaluations: Iterable[dict]) -> float:
        evaluations = list(evaluations)
        if not evaluations:
            return 0.0
        weights = {
            "technical_accuracy": 0.25,
            "relevance": 0.20,
            "clarity": 0.15,
            "problem_solving": 0.25,
            "communication": 0.15,
        }
        weighted = 0.0
        for item in evaluations:
            weighted += sum(self.clamp_score(item.get(k, 0)) * w for k, w in weights.items())
        return round((weighted / len(evaluations)) * 10, 1)

    def identify_strengths(self, evaluations: Iterable[dict]) -> list[str]:
        strengths = []
        for item in evaluations:
            strengths.extend(item.get("positive_observations", []))
        unique = list(dict.fromkeys(strengths))
        return unique[:8] if unique else ["The candidate completed the interview and provided answers for evaluation."]

    def identify_weaknesses(self, evaluations: Iterable[dict]) -> list[str]:
        weaknesses = []
        for item in evaluations:
            weaknesses.extend(item.get("missing_concepts", []))
            weaknesses.extend(item.get("improvement_areas", []))
        unique = list(dict.fromkeys(weaknesses))
        return unique[:8] if unique else ["Continue strengthening explanations and technical depth."]
