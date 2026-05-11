from src.models import Question, QuizState


def test_question_dataclass():
    question = Question(
        id=1,
        text="What is the capital of France?",
        options=["Paris", "London", "Berlin", "Madrid"],
        correct_answer=0,
        category="Geography"
    )
    assert question.id == 1
    assert question.text == "What is the capital of France?"
    assert question.options == ["Paris", "London", "Berlin", "Madrid"]
    assert question.correct_answer == 0
    assert question.category == "Geography"


def test_question_without_options():
    question = Question(
        id=2,
        text="What is 2 + 2?",
        options=None,
        correct_answer="4",
        category="Math"
    )
    assert question.options is None
    assert question.correct_answer == "4"


def test_quiz_state_dataclass():
    state = QuizState(
        current_question_index=0,
        score=0,
        user_answers=[]
    )
    assert state.current_question_index == 0
    assert state.score == 0
    assert state.user_answers == []


def test_quiz_state_with_answers():
    state = QuizState(
        current_question_index=2,
        score=3,
        user_answers=["Paris", "London"]
    )
    assert state.current_question_index == 2
    assert state.score == 3
    assert state.user_answers == ["Paris", "London"]


if __name__ == "__main__":
    test_question_dataclass()
    test_question_without_options()
    test_quiz_state_dataclass()
    test_quiz_state_with_answers()
    print("All tests passed!")
