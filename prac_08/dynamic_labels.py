"""Display one Kivy label for each name in a list."""

from kivy.app import App
from kivy.lang import Builder
from kivy.uix.label import Label


class DynamicLabelsApp(App):
    """Display the names in a vertical list."""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.names = ["Alex", "Mei", "Sam"]

    def build(self):
        """Create one label for each name and add it to the layout."""
        self.title = "Dynamic Labels"
        root = Builder.load_file("dynamic_labels.kv")
        for name in self.names:
            label = Label(text=name)
            root.ids.names_box.add_widget(label)
        return root


if __name__ == "__main__":
    DynamicLabelsApp().run()