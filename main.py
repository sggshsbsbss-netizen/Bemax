import sys
import os

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.core.window import Window

class MainLayout(BoxLayout):
    def __init__(self, **kwargs):
        super(MainLayout, self).__init__(**kwargs)
        self.orientation = 'vertical'
        self.padding = 20
        self.spacing = 20

        # Title Label
        self.title_label = Label(
            text="Welcome to BEMAX Groww",
            font_size='24sp',
            bold=True,
            size_hint=(1, 0.3)
        )
        self.add_widget(self.title_label)

        # Status Label
        self.status_label = Label(
            text="App initialized successfully!",
            font_size='16sp',
            size_hint=(1, 0.4)
        )
        self.add_widget(self.status_label)

        # Action Button
        self.btn = Button(
            text="Click Me",
            size_hint=(1, 0.3),
            background_color=(0.1, 0.6, 0.8, 1)
        )
        self.btn.bind(on_press=self.on_button_click)
        self.add_widget(self.btn)

    def on_button_click(self, instance):
        self.status_label.text = "BEMAX Trading System Active!"

class BemaxGrowwApp(App):
    def build(self):
        return MainLayout()

if __name__ == '__main__':
    BemaxGrowwApp().run()
