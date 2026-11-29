# StudyWise: Smart Study Planner and Exam Preparation Scheduler

**StudyWise** is a Python-based CLI application built to help college students and competitive exam aspirants organize multi-subject exam preparation. Instead of relying on static to-do lists, StudyWise evaluates topic difficulty, student confidence, exam weightage, and days remaining to calculate a rule-based priority score—telling you what to study first, generating day-wise timetables, and flagging schedule overloads.

---

## Key Features

* **Persistent Data Management:** Add, view, edit, and delete subjects and topics stored locally in `topics.csv`.
* **Rule-Based Priority Engine:** Computes a weighted priority score for every topic based on difficulty, confidence, exam importance, and exam proximity, categorizing topics into **High**, **Medium**, and **Low** priority.
* **Day-Wise Study Scheduler:** Allocates daily available study hours across ranked topics up to their respective exam dates.
* **Conflict & Overload Detector:** Identifies closely spaced exams and flags days where required study hours exceed available study time.
* **Progress Tracker & Reporting:** Logs completed study hours per topic, calculates completion percentages, exports summaries to `report.txt`, and supports optional Matplotlib bar charts.
* **Input Validation:** Menu-driven interface with validation loops for ratings (`1–5`), date formatting (`YYYY-MM-DD`), past-date checks, and empty strings.

---

## How Priority Scoring Works

Each topic receives a **Base Score** combined with an **Urgency Factor**:

$$\text{Base Score} = (2 \times \text{Difficulty}) + (3 \times (6 - \text{Confidence})) + (2 \times \text{Importance})$$

$$\text{Priority Score} = \text{Base Score} \times \text{Urgency Factor}$$

| Days Left Before Exam | Urgency Factor | Meaning |
| :--- | :---: | :--- |
| 3 days or fewer | `2.0` | Exam is imminent |
| 4 to 7 days | `1.5` | Exam is this week |
| 8 to 14 days | `1.2` | Exam within two weeks |
| More than 14 days | `1.0` | No extra urgency |

* **High Priority:** Score $\ge 30$
* **Medium Priority:** Score $18.0 - 29.9$
* **Low Priority:** Score $< 18.0$

---

## Tech Stack

* **Language:** Python 3
* **Standard Libraries:** `csv`, `datetime`, `os`, `sys`
* **Visualization (Optional):** `matplotlib`

---
