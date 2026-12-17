# Capital Cities Quiz

A simple geography quiz made using Python that runs in the terminal. The game includes 30 capital cities, three difficulty levels, a points system and three lives.

## User documentation

### How to run the quiz

Make sure Python 3 is installed and all the Python files are in the same folder. No additional libraries need to be installed.

Open the terminal and run:

`python3 main.py`

On Windows, you can also use `python main.py`.

### How to play

1. Enter your name and press Enter to start.
2. Choose a difficulty: easy, medium or hard.
3. Answer each question by typing the capital city.
4. Each correct answer earns one point, and each wrong answer costs one life.
5. The game ends after ten questions or when all three lives are lost.
6. Your final score, accuracy and remaining lives are displayed.
7. Choose whether to play again or exit.

Answers are not case-sensitive, and extra spaces are ignored. Both Brasília and Brasilia are accepted. You can also exit the game at any time by pressing Ctrl+C.

## Technical documentation

### Project structure

The program is split into separate Python files to keep the code organised and easier to maintain.

| File | Purpose |
|---|---|
| `main.py` | Starts the program and handles the main menu. |
| `questions.py` | Stores the questions and randomises their order. |
| `quiz.py` | Handles the game, points, lives and results. |
| `utils.py` | Contains reusable functions for checking input and answers. |
| `test_quiz.py` | Contains automated tests to check the program works correctly. |

### How the code works

The quiz uses dictionaries to store countries and their capitals. The questions are shuffled before each game so they appear in a random order without repeating.

Loops keep the game running, and if statements check answers and update the points and lives.

Functions handle smaller tasks, such as checking answers and calculating accuracy. The program checks for empty answers, invalid menu choices and division by zero.

Splitting the code into separate files makes it easier to understand, test and update. This is known as modular programming.

### Testing

Automated tests were created using Python's built-in `unittest` library.

To run the tests, use:

`python3 -m unittest -v`

All seven automated tests passed in the development environment, covering answer checking, question selection, accuracy, input validation and game completion.

### Limitations and future improvements

The quiz currently has a fixed set of 30 questions, and scores are not saved after closing the program.

Possible future improvements include:

- Adding more countries and capital cities.
- Adding categories based on continents.
- Saving high scores between games.
- Accepting more alternative spellings.
- Creating a graphical user interface (GUI).

A terminal-based interface was chosen to keep the program simple, lightweight and easy to run without installing additional packages.
