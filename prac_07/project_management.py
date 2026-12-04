"""Manage projects.
Estimate:20mins
Actual:22mins
"""

import csv
from datetime import datetime
from project import Project
from operator import attrgetter

FILENAME = "projects.txt"


MENU = """(L)oad projects
(S)ave projects
(D)isplay projects
(F)ilter projects by date
(A)dd new project
(U)pdate project
(Q)uit"""


def main():
    """Manage a list of projects until the user quits."""
    print("Welcome to Pythonic Project Management")
    projects = load_projects(FILENAME)
    print(f"Loaded {len(projects)} projects from {FILENAME}")

    print(MENU)
    choice = input(">>> ").strip().upper()
    while choice != "Q":
        try:
            if choice == "L":
                projects = load_projects(input("Load from file: ").strip())
            elif choice == "S":
                save_projects(input("Save to file: ").strip(), projects)
            elif choice == "D":
                display_projects(projects)
            elif choice == "F":
                filter_projects_by_date(projects)
            elif choice == "A":
                projects.append(get_new_project())
            elif choice == "U":
                update_project(projects)
            else:
                print("Invalid menu choice.")
        except (OSError, ValueError) as error:
            print(f"Could not complete that action: {error}")

        print(MENU)
        choice = input(">>> ").strip().upper()

    answer = input(f"Would you like to save to {FILENAME}? ").strip().lower()
    if answer.startswith("y"):
        save_projects(FILENAME, projects)
    print("Thank you for using custom-built project management software.")

def load_projects(filename):
    """Read projects from a tab-separated file with a header."""
    projects = []

    with open(filename, encoding="utf-8", newline="") as source:
         rows = csv.reader(source, delimiter="\t")
         next(rows)

         for name, date_text, priority, cost, completion in rows:
             start_date = datetime.strptime(date_text, "%d/%m/%Y").date()
             projects.append(Project(name, start_date, int(priority),
                                     float(cost), int(completion)))
    return projects


def display_projects(projects):
    """Display each group in priority order."""
    ordered_projects = sorted(projects)

    print("Incomplete projects:")
    for project in ordered_projects:
        if not project.is_complete():
            print(f"  {project}")

    print("Completed projects:")
    for project in ordered_projects:
        if project.is_complete():
            print(f"  {project}")


def save_projects(filename, projects):
    """Write all projects to a tab-separated file."""
    with open(filename, "w", newline="", encoding="utf-8") as destination:
        writer = csv.writer(destination, delimiter="\t")
        writer.writerow(["Name", "Start Date", "Priority", "Cost Estimate",
                         "Completion Percentage"])
        for project in projects:
            writer.writerow([project.name, project.start_date.strftime("%d/%m/%Y"),
                             project.priority, project.cost_estimate, project.completion])


def filter_projects_by_date(projects):
    """Display projects starting after the chosen date, in date order."""
    text = input("Show projects that start after date (dd/mm/yyyy): ")
    cutoff = datetime.strptime(text.strip(), "%d/%m/%Y").date()
    for project in sorted(projects, key=attrgetter("start_date")):
        if project.start_date > cutoff:
            print(project)


def parse_percentage(text):
    """Convert a completion percentage to an integer from 0 to 100."""
    percentage = int(text)
    if not 0 <= percentage <= 100:
        raise ValueError("Percentage must be between 0 and 100.")
    return percentage


def get_new_project():
    """Read the details for one new project."""
    print("Let's add a new project")
    name = input("Name: ").strip()
    start_date = datetime.strptime(input("Start date (dd/mm/yyyy): ").strip(),
                                   "%d/%m/%Y").date()
    priority = int(input("Priority: "))
    cost = float(input("Cost estimate: $"))
    completion = parse_percentage(input("Percent complete: "))
    return Project(name, start_date, priority, cost, completion)


def update_project(projects):
    """Update the chosen project, keeping any field left blank."""
    if not projects:
        print("No projects to update.")
        return

    for index, project in enumerate(projects):
        print(f"{index} {project}")

    index = int(input("Project choice: "))
    if not 0 <= index < len(projects):
        print("Invalid project number.")
        return

    project = projects[index]
    print(project)
    percentage_text = input("New Percentage: ").strip()
    priority_text = input("New Priority: ").strip()

    completion = parse_percentage(percentage_text) if percentage_text else project.completion
    priority = int(priority_text) if priority_text else project.priority
    project.completion = completion
    project.priority = priority
if __name__ == "__main__":
    main()