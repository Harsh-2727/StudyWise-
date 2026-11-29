"""
StudyWise - Smart Study Planner and Exam Preparation Scheduler
Milestone 1 prototype: topic storage (CSV), validated input,
priority scoring and ranking of study topics.
"""
import csv
import os
import sys
from datetime import date, datetime

DATA_FILE = "topics.csv"
FIELDS = ["subject", "topic", "difficulty", "confidence", "weightage", "exam_date"]


# ---------- File handling ----------
def load_topics(filename=DATA_FILE):
    """Read topics from a CSV file and return a list of dictionaries."""
    topics = []
    if not os.path.exists(filename):
        return topics
    with open(filename, newline="") as f:
        for row in csv.DictReader(f):
            for key in ("difficulty", "confidence", "weightage"):
                row[key] = int(row[key])
            row["exam_date"] = datetime.strptime(row["exam_date"], "%Y-%m-%d").date()
            topics.append(row)
    return topics


def save_topics(topics, filename=DATA_FILE):
    """Write all topics back to the CSV file."""
    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        for t in topics:
            row = dict(t)
            row["exam_date"] = t["exam_date"].isoformat()
            writer.writerow(row)


# ---------- Input validation ----------
def read_text(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("  This field cannot be empty.")


def read_int(prompt, low, high):
    while True:
        value = input(prompt).strip()
        if value.isdigit() and low <= int(value) <= high:
            return int(value)
        print(f"  Invalid input. Enter a whole number between {low} and {high}.")


def read_date(prompt, today):
    while True:
        value = input(prompt).strip()
        try:
            exam_date = datetime.strptime(value, "%Y-%m-%d").date()
        except ValueError:
            print("  Invalid date. Use the format YYYY-MM-DD.")
            continue
        if exam_date < today:
            print("  Exam date cannot be in the past.")
            continue
        return exam_date


def add_topic(topics, today):
    """Ask the user for topic details, validate them and store the topic."""
    print("\n--- Add a new topic ---")
    topic = {
        "subject": read_text("Subject: "),
        "topic": read_text("Topic: "),
        "difficulty": read_int("Difficulty (1-5): ", 1, 5),
        "confidence": read_int("Your confidence (1-5): ", 1, 5),
        "weightage": read_int("Exam importance (1-5): ", 1, 5),
        "exam_date": read_date("Exam date (YYYY-MM-DD): ", today),
    }
    topics.append(topic)
    save_topics(topics)
    print("Topic saved.")


# ---------- Computational feature: priority scoring ----------
def urgency_factor(days_left):
    """Rule-based multiplier: the closer the exam, the higher the urgency."""
    if days_left <= 3:
        return 2.0
    elif days_left <= 7:
        return 1.5
    elif days_left <= 14:
        return 1.2
    return 1.0


def priority_score(topic, today):
    """Score = (2*difficulty + 3*(6-confidence) + 2*weightage) * urgency."""
    days_left = (topic["exam_date"] - today).days
    base = (2 * topic["difficulty"]
            + 3 * (6 - topic["confidence"])
            + 2 * topic["weightage"])
    return round(base * urgency_factor(days_left), 1)


def priority_label(score):
    if score >= 30:
        return "High"
    elif score >= 18:
        return "Medium"
    return "Low"


def rank_topics(topics, today):
    """Return (topic, score) pairs sorted from highest to lowest priority."""
    scored = [(t, priority_score(t, today)) for t in topics]
    scored.sort(key=lambda pair: pair[1], reverse=True)
    return scored


def show_ranking(topics, today):
    if not topics:
        print("\nNo topics available. Add some topics first.")
        return
    print("\n--- Study Priority Ranking ---")
    print(f"{'Rank':<5}{'Subject':<13}{'Topic':<27}{'Days':>5}{'Score':>8}  Priority")
    print("-" * 70)
    for rank, (t, score) in enumerate(rank_topics(topics, today), start=1):
        days_left = (t["exam_date"] - today).days
        print(f"{rank:<5}{t['subject']:<13}{t['topic']:<27}{days_left:>5}"
              f"{score:>8}  {priority_label(score)}")


# ---------- Main menu ----------
def main():
    today = date.today()
    if len(sys.argv) > 1:          # optional test date: python studywise_prototype.py 2026-10-01
        today = datetime.strptime(sys.argv[1], "%Y-%m-%d").date()
    topics = load_topics()
    while True:
        print("\n===== StudyWise =====")
        print("1. Add a topic")
        print("2. View priority ranking")
        print("3. Exit")
        choice = input("Enter choice (1-3): ").strip()
        if choice == "1":
            add_topic(topics, today)
        elif choice == "2":
            show_ranking(topics, today)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2 or 3.")


if __name__ == "__main__":
    main()
