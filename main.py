from quiz import run_quiz
from utils import get_choice, get_non_empty


def main():
    print('=' * 36)
    print('       CAPITAL CITIES QUIZ')
    print('=' * 36)
    # get the player's name before starting the game
    name = get_non_empty('Enter your name: ')
    print(f'Hi {name}, welcome to the quiz!')
    print('You have three lives and earn one point per correct answer.')
    input('Press Enter to start...')

    # let the player start another game without restarting the program
    while True:
        print('\n1. Easy\n2. Medium\n3. Hard')
        choice = get_choice('Choose a difficulty (1-3): ', ('1', '2', '3'))
        # use the menu choice to pick a question bank
        if choice == '1':
            difficulty = 'easy'
        elif choice == '2':
            difficulty = 'medium'
        else:
            difficulty = 'hard'

        # start a new round

        run_quiz(name, difficulty)
        # ask if the player wants another round
        again = get_choice('Play again? (y/n): ', ('y', 'n'))
        if again == 'n':
            print(f'Thanks for playing, {name}!')
            break


# only start the game when this file is run directly
if __name__ == '__main__':
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print('\nQuiz closed. Goodbye!')
