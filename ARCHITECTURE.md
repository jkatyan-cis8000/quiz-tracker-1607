# ARCHITECTURE.md

Written by team-lead before spawning teammates. This is the shared blueprint —
teammates read it to understand what they are building and how their module fits.
Update it when the structure changes; do not let it drift from the actual code.

## Module Structure

- `src/models.py`: Data classes for Question (id, text, options, correct_answer, category) and QuizState (current_question_index, score, answers)
- `src/question_bank.py`: QuestionBank class - loads questions from JSON/YAML config files, supports multiple categories
- `src/quiz_engine.py`: QuizEngine class - manages quiz flow, tracks score, validates answers, calculates final results
- `src/ui.py`: User interface - displays questions, handles user input, shows results and correct answers
- `main.py`: Entry point - orchestrates the quiz game

## Interfaces

- **models.py** exposes:
  - `Question` dataclass: id: int, text: str, options: List[str] | None, correct_answer: str | int, category: str
  - `QuizState` dataclass: current_question_index: int, score: int, user_answers: List[str]

- **question_bank.py** exposes:
  - `QuestionBank` class:
    - `load_questions(path: str) -> List[Question]`: loads from JSON/YAML
    - `get_questions_by_category(category: str) -> List[Question]`
    - `get_random_questions(count: int, category: str | None) -> List[Question]`

- **quiz_engine.py** exposes:
  - `QuizEngine` class:
    - `__init__(questions: List[Question], show_correct_answer: bool = False)`
    - `get_current_question() -> Question`
    - `submit_answer(answer: str) -> bool`: returns True if correct
    - `has_next() -> bool`
    - `next_question() -> None`
    - `get_final_score() -> int`
    - `get_all_answers() -> List[Tuple[Question, str]]`

- **ui.py** exposes:
  - `QuizUI` class:
    - `display_question(question: Question) -> str`: shows options, gets user input
    - `display_results(score: int, total: int, show_correct: bool, answers: List)`

## Shared Data Structures

- `Question`:
  ```python
  @dataclass
  class Question:
      id: int
      text: str
      options: List[str] | None  # None for short-answer questions
      correct_answer: str | int   # str for text, int for option index
      category: str
  ```

- `QuizState`:
  ```python
  @dataclass
  class QuizState:
      current_question_index: int
      score: int
      user_answers: List[str]
  ```

## External Dependencies

- No external dependencies required. Uses only Python standard library (dataclasses, json, typing).
