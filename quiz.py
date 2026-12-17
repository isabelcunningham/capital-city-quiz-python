from questions import get_questions
from utils import get_non_empty, check_answer


def calculate_accuracy(points, attempted):
    # avoid dividing by zero if no questions were answered
    if attempted == 0:
        return 0
    return (points / attempted) * 100


def display_results(name, points, attempted, lives):
    print('\n' + '=' * 36)
    if lives == 0:
        print('Game over!')
    else:
        print('Quiz complete!')
    print(f'Player: {name}')
    print(f'Final score: {points}/{attempted}')
    print(f'Accuracy: {calculate_accuracy(points, attempted):.1f}%')
    print(f'Lives remaining: {lives}')
    print('=' * 36)


def run_quiz(name, difficulty):
    # reset the score and lives at the start of each game
    points = 0
    lives = 3
    attempted = 0
    questions = get_questions(difficulty)

    # stop when all questions are answered or all lives are lost
    for country, capital in questions:
        print(f'\nQuestion {attempted + 1} of {len(questions)}')
        answer = get_non_empty(f'What is the capital of {country}? ')
        attempted += 1

        # add a point for a correct answer or take away a life
        if check_answer(answer, capital):
            points += 1
            print('Correct!')
        else:
            lives -= 1
            print(f'Wrong! The answer is {capital}.')

        print(f'Points: {points} | Lives: {lives}')
        # leave the loop when the player runs out of lives
        if lives == 0:
            break

    display_results(name, points, attempted, lives)
