class QuizBrain:
    def __init__(self, q_list):
        self.question_number = 0
        self.question_list = q_list
        self.score = 0

    def next_question(self):
        current_question = self.question_list[self.question_number]
        self.question_number += 1
        answer = input(f"Q.{self.question_number}: {current_question.text} (True/False)").lower()
        self.evaluate_answer(answer, current_question)

    def still_has_questions(self):
        return self.question_number < len(self.question_list)

    def evaluate_answer(self, answer, current_question):
        correct_answer = current_question.answer
        if answer == correct_answer.lower():
            self.score += 1
            print("Correct!")
        else:
            print("Incorrect!")
        print(f"Correct answer is {correct_answer} \t Your score is {self.score}/{self.question_number}")
        print("\n")