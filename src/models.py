from dataclasses import dataclass
from typing import List, Optional


@dataclass
class Question:
    id: int
    text: str
    options: Optional[List[str]]
    correct_answer: str | int
    category: str


@dataclass
class QuizState:
    current_question_index: int
    score: int
    user_answers: List[str]
