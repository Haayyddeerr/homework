def find_student(students: dict, sid: str) -> dict | None:
    return students.get(sid)
def main() -> None:
    students = {
        "s01": {"name": "Mia", "scores": [84]},
        "s02": {"name": "Leo", "scores": [91]},
    }
    for sid in ("s01", "s99"):
        student = find_student(students, sid)
        print(student["name"] if student is not None else "Unknown ID")
if __name__ == "__main__":
    main()
