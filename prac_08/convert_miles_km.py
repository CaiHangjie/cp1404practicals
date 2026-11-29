"""Convert miles to kilometres using a Kivy interface."""

from kivy.app import App
from kivy.lang import Builder
from kivy.properties import StringProperty

KM_PER_MILE = 1.60934


def get_miles(text):
    """Read a number of miles, treating invalid input as zero."""
    try:
        return float(text)
    except ValueError:
        return 0.0


class MilesConverterApp(App):
    """Display the distance in kilometres as the miles change."""

    kilometres_text = StringProperty("0.0")

    def build(self):
        self.title = "Convert Miles to Kilometres"
        return Builder.load_file("convert_miles_km.kv")

    def convert(self, text):
        """Update the distance shown in kilometres."""
        self.kilometres_text = str(get_miles(text) * KM_PER_MILE)

    def change_miles(self, step):
        """Adjust the input by one mile."""
        field = self.root.ids.miles_input
        field.text = str(get_miles(field.text) + step)


if __name__ == "__main__":
    MilesConverterApp().run()