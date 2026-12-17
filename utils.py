def get_non_empty(prompt):
    # keep asking until the player enters something
    while True:
        answer = input(prompt).strip()
        if answer != '':
            return answer
        print('Please enter a value.')


def get_choice(prompt, choices):
    # only accept one of the available choices
    while True:
        answer = get_non_empty(prompt).lower()
        if answer in choices:
            return answer
        print('Invalid choice. Please try again.')


def check_answer(answer, correct_answer):
    # ignore capital letters and extra spaces between words
    answer = ' '.join(answer.lower().split())
    correct_answer = ' '.join(correct_answer.lower().split())

    # accept both common spellings of Brasilia
    if answer == 'brasília':
        answer = 'brasilia'

    return answer == correct_answer
