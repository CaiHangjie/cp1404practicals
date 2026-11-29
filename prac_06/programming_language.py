"""
CP1404 Practical 06 - Programming language class.
Estimate:40mins
Start time:18:53
Actual:28mins
"""

class ProgrammingLanguage:
    """Represent a programming language."""

    def __init__(self, name, typing, reflection, year):
        """Store the details of this programming language."""
        self.name = name
        self.typing = typing
        self.reflection = reflection
        self.year = year

    def is_dynamic(self):
        """Return True if the language uses dynamic typing."""
        return self.typing == "Dynamic"

    def __str__(self):
        """Return a description of this programming language."""
        return (f"{self.name}, {self.typing} Typing, "
                f"Reflection={self.reflection}, First appeared in {self.year}")