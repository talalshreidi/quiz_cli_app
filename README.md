
# OpenTDB CLI Quiz Tool

A simple command-line quiz application that fetches True/False questions from the Open Trivia Database API.

## Features

- Fetches 10 random True/False questions from OpenTDB API
- Randomizes question order for each quiz session
- Tracks and displays your score
- Provides immediate feedback for each answer
- Handles API errors gracefully

## Future Improvements
- Add multiple-choice question support
- Implement a timer for each question
- Add custom user settings (number of questions, difficulty level, categories, etc.)
- Add GUI version of the quiz

## Requirements

- Python 3.x
- `requests` library

## Installation

1. Clone or download this repository
2. Install the required dependency:
    ```bash
    pip install requests
    ```

## Usage

Run the quiz application:

```bash
python main.py
```

The application will:
1. Fetch 10 True/False questions from the OpenTDB API
2. Present questions one by one
3. Accept "True" or "False" answers (case-insensitive)
4. Show your final score at the end

## Example

```
What is the capital of France?
True/False: true
Correct!

The Earth is flat.
True/False: false
Correct!

Quiz completed! Your final score is: 8/10
```

## API

This tool uses the [Open Trivia Database](https://opentdb.com/) API to fetch questions.

## License
This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## Author
Created by Talal Shreidi.
