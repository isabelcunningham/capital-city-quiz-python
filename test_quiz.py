import unittest
from unittest.mock import patch
from questions import get_questions, QUESTIONS
from quiz import calculate_accuracy, run_quiz
from utils import check_answer, get_choice, get_non_empty


class QuizTests(unittest.TestCase):
    # check that different capital letters and spaces are accepted
    def test_answers(self):
        self.assertTrue(check_answer('  pARis ', 'Paris'))
        self.assertTrue(check_answer('Brasília', 'Brasilia'))
        self.assertFalse(check_answer('Rome', 'Paris'))

    # make sure each level has all ten questions with no duplicates
    def test_questions(self):
        for level in QUESTIONS:
            questions = get_questions(level)
            self.assertEqual(len(questions), 10)
            self.assertEqual(dict(questions), QUESTIONS[level])

    def test_accuracy(self):
        self.assertEqual(calculate_accuracy(3, 4), 75)
        self.assertEqual(calculate_accuracy(0, 0), 0)

    @patch('builtins.print')
    @patch('builtins.input', side_effect=['', 'Alex'])
    def test_empty_input(self, mock_input, mock_print):
        self.assertEqual(get_non_empty('Name: '), 'Alex')

    @patch('builtins.print')
    @patch('builtins.input', side_effect=['9', '2'])
    def test_invalid_choice(self, mock_input, mock_print):
        self.assertEqual(get_choice('Choice: ', ('1', '2')), '2')

    # simulate a game without needing someone to type answers
    @patch('quiz.display_results')
    @patch('quiz.get_non_empty', return_value='wrong')
    def test_three_lives(self, mock_input, mock_results):
        run_quiz('Alex', 'easy')
        mock_results.assert_called_once_with('Alex', 0, 3, 0)

    # simulate a game without needing someone to type answers
    @patch('quiz.display_results')
    @patch('quiz.get_questions', return_value=[('France', 'Paris')])
    @patch('quiz.get_non_empty', return_value='Paris')
    def test_completion(self, mock_input, mock_questions, mock_results):
        run_quiz('Alex', 'easy')
        mock_results.assert_called_once_with('Alex', 1, 1, 3)


if __name__ == '__main__':
    unittest.main()
