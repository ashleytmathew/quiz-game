# True/False Quiz Game

A command-line trivia quiz built in Python to practice object-oriented programming. The game asks 12 true/false questions, checks each answer, and keeps a running score.

## How It Works

The project is split into three classes/modules, each with a single responsibility:

| File | Role |
|------|------|
| `main.py` | Entry point — builds the question bank and runs the quiz loop |
| `question_model.py` | `Question` class — holds a question's text and answer |
| `quiz_brain.py` | `QuizBrain` class — asks questions, checks answers, tracks score |
| `data.py` | The question bank (list of dictionaries) |

## Run It

Requires Python 3 (no external dependencies).

```bash
python3 main.py
```

Answer each question with `True` or `False` (case-insensitive). Your score is shown after every question and at the end.

## Sample Output

```
Q.1: A slug's blood is green. (True/False) true
Correct!
Correct answer is True 	 Your score is 1/1
```

## What This Project Demonstrates

- Object-oriented design: separating the data model (`Question`), game logic (`QuizBrain`), and entry point
- Working with lists of dictionaries and constructing objects from data
- Control flow with a `while` loop driven by game state
