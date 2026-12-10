"""Lesson 15.9: a small gradebook organized into functions.

Student records use the Lesson 14 style: {student_id: {name, scores}}.
"""


def average(scores: list[int]) -> float | None:
    """Return the arithmetic mean, or None when there are no scores."""
    if not scores:
        return None
    return sum(scores) / len(scores)


def add_student(students: dict, sid: str, name: str) -> bool:
    """Add a student unless the ID or name is blank or the ID exists."""
    if not sid.strip() or not name.strip() or sid in students:
        return False
    students[sid] = {"name": name.strip(), "scores": []}
    return True


def add_grade(students: dict, sid: str, score: int) -> bool:
    """Append an in-range score to a known student; otherwise do nothing."""
    if sid not in students or not 0 <= score <= 100:
        return False
    students[sid]["scores"].append(score)
    return True


def report(students: dict) -> None:
    """Display each student's record and average, if available."""
    if not students:
        print("No students.")
        return
    for sid, record in students.items():
        mean = average(record["scores"])
        mean_text = f"{mean:.1f}" if mean is not None else "No scores"
        print(f"{sid}: {record['name']} | scores={record['scores']} | average={mean_text}")


def main() -> None:
    """Run a simple text menu; all mutable gradebook data stays local."""
    students: dict[str, dict] = {}
    while True:
        print("\n1) Add student  2) Add grade  3) Show report  4) Quit")
        choice = input("Choose: ").strip()
        if choice == "1":
            sid = input("Student ID: ").strip()
            name = input("Name: ").strip()
            print("Student added." if add_student(students, sid, name) else "Could not add student.")
        elif choice == "2":
            sid = input("Student ID: ").strip()
            try:
                score = int(input("Score (0-100): "))
            except ValueError:
                print("Score must be an integer.")
                continue
            print("Grade added." if add_grade(students, sid, score) else "Could not add grade.")
        elif choice == "3":
            report(students)
        elif choice == "4":
            break
        else:
            print("Choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
