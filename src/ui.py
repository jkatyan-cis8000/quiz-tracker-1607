from typing import List

from src.models import Question


class QuizUI:
    def display_question(self, question: Question) -> str:
        print(f"\n{question.text}")
        if question.options:
            for i, option in enumerate(question.options):
                print(f"{i + 1}. {option}")
        answer = input("Enter your answer: ").strip()
        return answer

    def display_results(
        self, score: int, total: int, show_correct: bool, answers: List
    ) -> None:
        print(f"\nQuiz completed!")
        print(f"Score: {score}/{total}")
        if show_correct:
            print("\nCorrect answers:")
            for question, user_answer in answers:
                print(f"Q: {question.text}")
                print(f"Your answer: {user_answer}")
                if question.options:
                    correct = question.options[int(question.correct_answer)]
                else:
                    correct = str(question.correct_answer)
                print(f"Correct answer: {correct}")
