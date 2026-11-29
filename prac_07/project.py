class Project:
        """Represent one project from the project file."""

        def __init__(self, name, start_date, priority, cost_estimate, completion):
            self.name = name
            self.start_date = start_date
            self.priority = priority
            self.cost_estimate = cost_estimate
            self.completion = completion
        def __str__(self):
            return (f"{self.name}, start: {self.start_date:%d/%m/%Y}, "
                    f"priority {self.priority}, estimate: ${self.cost_estimate:.2f}, "
                    f"completion: {self.completion}%")

        def is_complete(self):
            """Return True when the project is fully complete."""
            return self.completion == 100

        def __lt__(self, other):
            """Compare projects by priority."""
            return self.priority < other.priority
