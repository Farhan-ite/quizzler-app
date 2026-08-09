import html


class QuizBrain:

    def __init__(self, questions):
        self.current_question = None
        self.question_number =0
        self.score = 0
        self.question_list = questions

    def still_has_question(self):
        if self.question_number < len(self.question_list):
            return True

    def next_question(self):
        self.current_question = self.question_list[self.question_number]
        self.question_number += 1
        q_text = html.unescape(self.current_question.question_text)
        return f'Question {self.question_number}: {q_text}?'


    def check_answer(self, user_answer):
       if user_answer.lower() == self.current_question.answer.lower():
           self.score += 1
           return True
       else:
           return False


