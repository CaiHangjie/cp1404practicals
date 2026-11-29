"""Greet the user by name and clear the greeting."""

from kivy.app import App
from kivy.lang import Builder


class BoxLayoutDemo(App):
    """Display the greeting window."""

    def build(self):
        """Load the window layout."""
        self.title = "Box Layout Demo"
        return Builder.load_file("box_layout.kv")

    def handle_greet(self):
        """Display a greeting using the entered name."""
        name = self.root.ids.input_name.text
        self.root.ids.output_label.text = f"Hello {name}"

    def handle_clear(self):
        """Clear the name and the greeting."""
        self.root.ids.input_name.text = ""
        self.root.ids.output_label.text = ""


if __name__ == "__main__":
    BoxLayoutDemo().run()