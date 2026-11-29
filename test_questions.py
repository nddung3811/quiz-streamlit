import unittest

from questions import validate_questions


class QuestionsTest(unittest.TestCase):
    def setUp(self):
        self.question = {"question": "2 + 2?", "options": ["3", "4"], "correct_answers": [1]}

    def test_valid_single_and_multiple(self):
        self.assertEqual(validate_questions([self.question]), [self.question])
        self.question.update(type="multiple", correct_answers=[0, 1])
        self.assertEqual(validate_questions([self.question]), [self.question])

    def test_rejects_malformed_exam(self):
        for exam in ([], {}, [None], [{**self.question, "correct_answers": []}],
                     [{**self.question, "correct_answers": [True]}],
                     [{**self.question, "correct_answers": [2]}],
                     [{**self.question, "options": ["4", "4"]}],
                     [{**self.question, "type": "unknown"}]):
            with self.subTest(exam=exam), self.assertRaises(ValueError):
                validate_questions(exam)
