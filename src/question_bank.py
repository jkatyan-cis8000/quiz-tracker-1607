import json
from typing import List, Optional

from src.models import Question


class QuestionBank:
    def __init__(self) -> None:
        self._questions: List[Question] = []
        self._questions_by_category: dict[str, List[Question]] = {}

    def load_questions(self, path: str) -> List[Question]:
        with open(path, "r") as f:
            data = json.load(f)
        self._questions = []
        for item in data:
            question = Question(
                id=item["id"],
                text=item["text"],
                options=item.get("options"),
                correct_answer=item["correct_answer"],
                category=item["category"],
            )
            self._questions.append(question)
        self._build_category_index()
        return self._questions

    def _build_category_index(self) -> None:
        self._questions_by_category = {}
        for q in self._questions:
            if q.category not in self._questions_by_category:
                self._questions_by_category[q.category] = []
            self._questions_by_category[q.category].append(q)

    def get_questions_by_category(self, category: str) -> List[Question]:
        return self._questions_by_category.get(category, [])

    def get_random_questions(self, count: int, category: Optional[str]) -> List[Question]:
        if category:
            questions = self._questions_by_category.get(category, [])
        else:
            questions = self._questions
        return questions[:count]
