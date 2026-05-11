import sys

from src.question_bank import QuestionBank
from src.quiz_engine import QuizEngine
from src.ui import QuizUI


def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <questions.json>")
        sys.exit(1)
    
    questions_path = sys.argv[1]
    
    question_bank = QuestionBank()
    questions = question_bank.load_questions(questions_path)
    
    if not questions:
        print("No questions found.")
        sys.exit(1)
    
    quiz_engine = QuizEngine(questions, show_correct_answer=True)
    ui = QuizUI()
    
    while True:
        current_question = quiz_engine.get_current_question()
        answer = ui.display_question(current_question)
        quiz_engine.submit_answer(answer)
        
        if not quiz_engine.has_next():
            break
        quiz_engine.next_question()
    
    score = quiz_engine.get_final_score()
    total = len(questions)
    answers = quiz_engine.get_all_answers()
    
    ui.display_results(score, total, quiz_engine._show_correct_answer, answers)


if __name__ == "__main__":
    main()
