"""Load subject records and display their teaching details."""

FILENAME = "subject_data.txt"


def main():
    """Load subjects and display their details."""
    subjects = load_subjects(FILENAME)
    display_subjects(subjects)


def load_subjects(filename):
    """Load subject codes, lecturers, and student counts from a file."""
    subjects = []
    with open(filename, "r", encoding="utf-8") as in_file:
        for line in in_file:
            parts = line.strip().split(",")
            subject = [parts[0], parts[1], int(parts[2])]
            subjects.append(subject)
    return subjects


def display_subjects(subjects):
    """Display the lecturer and student count for each subject."""
    for subject_code, lecturer, number_of_students in subjects:
        print(f"{subject_code} is taught by {lecturer:12} "
              f"and has {number_of_students:3} students")


main()
