"""Square a number using a Kivy interface."""

from kivy.app import App
from kivy.core.window import Window
from kivy.lang import Builder


class SquareNumberApp(App):
    """Display the square of the number entered by the user."""

    def build(self):
        """Load the layout for the square calculator."""
        self.title = "Square Number 2"
        Window.size = (420, 160)
        return Builder.load_file("squaring.kv")

    def handle_calculate(self, value):
        """Convert the input text to a number and display its square."""
        try:
            number = float(value)
        except ValueError:
            self.root.ids.output_label.text = ""
            return

        self.root.ids.output_label.text = str(number ** 2)


if __name__ == "__main__":
    SquareNumberApp().run()