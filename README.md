# Quizzler App

A desktop true-or-false quiz built with Python and Tkinter. The app retrieves fresh questions from the [Open Trivia Database](https://opentdb.com/), tracks the player's score, gives immediate visual feedback, and disables the controls when the quiz is complete.

## Features

- Fetches 10 true-or-false questions from an external API
- Displays questions in a Tkinter graphical interface
- Decodes HTML entities in API question text
- Tracks and displays the player's score
- Shows green or red feedback after each answer
- Automatically advances to the next question
- Detects the end of the quiz and disables both answer buttons

## What I learned

Completing this project helped me practice:

- Building a desktop GUI with Tkinter widgets such as `Tk`, `Canvas`, `Label`, and `Button`
- Laying out widgets with Tkinter's grid system
- Connecting button commands to callback methods
- Using `after()` to schedule the next question without freezing the interface
- Separating an application into data, model, quiz logic, and UI modules
- Applying object-oriented programming with classes, attributes, methods, and type hints
- Passing a `QuizBrain` object into the UI and keeping application state in one place
- Making HTTP GET requests with the `requests` library
- Supplying API query parameters and checking responses with `raise_for_status()`
- Parsing JSON data into Python dictionaries and objects
- Using `html.unescape()` to display encoded question text correctly
- Comparing answers without case sensitivity
- Updating the score exactly once for each correct answer
- Checking whether questions remain before reading the next list item
- Disabling interface controls when the quiz finishes
- Debugging callback logic, including finding a score bug caused by calling `check_answer()` twice

## Project structure

```text
quizzler-app/
├── images/             # True and false button graphics
├── data.py             # Retrieves questions from the API
├── main.py             # Builds the question bank and starts the app
├── question_model.py   # Defines a question object
├── quiz_brain.py       # Manages questions, answers, and score
└── ui.py               # Builds and updates the Tkinter interface
```

## Installation

1. Clone the repository and enter its directory.
2. Install the dependency:

   ```bash
   python3 -m pip install requests
   ```

3. Run the application:

   ```bash
   python3 main.py
   ```

An internet connection is required while the application starts so it can retrieve quiz questions.

## How it works

`data.py` requests true-or-false questions from Open Trivia DB. `main.py` converts each result into a `Question` object and gives the question bank to `QuizBrain`. The `QuizInterface` asks the quiz brain for questions, sends it the player's answers, displays feedback, and refreshes the score.

