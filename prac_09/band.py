"""Represent a band and its musicians."""


class Band:
    """A named group of musicians."""

    def __init__(self, name):
        """Create a band with an empty list of musicians."""
        self.name = name
        self.musicians = []

    def add(self, musician):
        """Add a musician to the band."""
        self.musicians.append(musician)

    def __str__(self):
        """Return the band name and the details of its musicians."""
        members = ", ".join(str(musician) for musician in self.musicians)
        return f"{self.name} ({members})"

    def play(self):
        """Return one line of playing information per musician."""
        return "\n".join(musician.play() for musician in self.musicians)