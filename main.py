## OpenTDB Api CLI Quiz Tool
import requests
import random
import argparse

API_URL = "https://opentdb.com/api.php?amount=10&type=boolean"

def fetch_questions():
    try:
        response = requests.get(API_URL)
        response.raise_for_status()
        data = response.json()
        if data['response_code'] != 0:
            raise ValueError("API returned an error response code.")
        return data['results']
    except requests.RequestException as e:
        print(f"Error fetching questions: {e}")
        return []
    except ValueError as ve:
        print(ve)
        return []


def run_quiz(questions):
    score = 0
    random.shuffle(questions)

    for question in questions:
        print("\n" + question['question'])
        answer = input("True/False: ").strip().lower()
        correct_answer = question['correct_answer'].lower()
        if answer == correct_answer:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong! The correct answer was: {question['correct_answer']}")
    print(f"\nQuiz completed! Your final score is: {score}/{len(questions)}")

if __name__ == "__main__":
    data = fetch_questions()
    run_quiz(data)