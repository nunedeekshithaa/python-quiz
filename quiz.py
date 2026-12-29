"""QuizCraft - a terminal quiz that reads its questions from a text file."""

import random
from pathlib import Path

QUESTIONS_FILE = Path(__file__).parent / "questions.txt"


def load_questions(path):
    """Read 'question|answer' lines and return a list of dictionaries."""
    questions = []
    with open(path, encoding="utf-8-sig") as file:
        for number, line in enumerate(file, start=1):
            line = line.strip()
            if not line:
                continue  # skip blank lines

            question, separator, answer_text = line.partition("|")
            # Several accepted answers can be separated by commas
            answers = [a.strip() for a in answer_text.split(",") if a.strip()]

            if not separator or not question.strip() or not answers:
                print(f"Warning: skipped badly formatted line {number}: {line}")
                continue

            questions.append({"question": question.strip(), "answers": answers})
    return questions


def ask_question(q):
    """Ask one question. Return True if the answer is correct."""
    print(f"\n{q['question']}")
    reply = input("Your answer: ").strip().lower()
    correct = reply in [a.strip().lower() for a in q["answers"]]
    print("Correct!" if correct else "Wrong.")
    return correct


def ask_how_many(total):
    """Keep asking until the user gives a number from 1 to total."""
    while True:
        reply = input(f"How many questions? (1-{total}): ").strip()
        if reply.isdecimal() and 1 <= int(reply) <= total:
            return int(reply)
        print("Please enter a valid number.")


def show_score(score, total, wrong):
    """Print the score, percentage and the questions answered wrongly."""
    print("\n===== Quiz Summary =====")
    print(f"Score: {score}/{total}")
    print(f"Percentage: {score / total * 100:.1f}%")

    if not wrong:
        print("Perfect! No wrong answers.")
        return

    print("\nReview these:")
    for q in wrong:
        print(f"- {q['question']}")
        print(f"  Correct answer: {' or '.join(q['answers'])}")


def play_round(questions):
    """Run one full quiz."""
    count = ask_how_many(len(questions))
    random.shuffle(questions)

    score = 0
    wrong = []
    for q in questions[:count]:
        if ask_question(q):
            score += 1
        else:
            wrong.append(q)

    show_score(score, count, wrong)


def main():
    print("Welcome to QuizCraft!")
    try:
        questions = load_questions(QUESTIONS_FILE)
    except FileNotFoundError:
        print(f"Could not find {QUESTIONS_FILE}")
        return

    if not questions:
        print("No valid questions found in the file.")
        return

    while True:
        play_round(questions)
        if input("\nPlay again? (y/n): ").strip().lower() != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
