from typing import List, Tuple

from src.models import Question


class QuizEngine:
    def __init__(self, questions: List[Question], show_correct_answer: bool = False) -> None:
        self._questions = questions
        self._show_correct_answer = show_correct_answer
        self._current_index = 0
        self._score = 0
        self._answers: List[Tuple[Question, str]] = []

    def get_current_question(self) -> Question:
        return self._questions[self._current_index]

    def submit_answer(self, answer: str) -> bool:
        question = self._questions[self._current_index]
        is_correct = answer == str(question.correct_answer)
        if is_correct:
            self._score += 1
        self._answers.append((question, answer))
        return is_correct

    def has_next(self) -> bool:
        return self._current_index < len(self._questions) - 1

    def next_question(self) -> None:
        self._current_index += 1

    def get_final_score(self) -> int:
        return self._score

    def get_all_answers(self) -> List[Tuple[Question, str]]:
        return self._answers
