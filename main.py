from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button


class HelloBox(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=20, spacing=10, **kwargs)
        self.label = Label(text="Hola desde Kivy", font_size=24)
        self.button = Button(text="Cambiar texto")

        self.button.bind(on_press=self.change_text)

        self.add_widget(self.label)
        self.add_widget(self.button)

    def change_text(self, instance):
        self.label.text = "¡Kivy funciona en escritorio y móvil!"


class HelloKivyApp(App):
    def build(self):
        return HelloBox()


if __name__ == "__main__":
    HelloKivyApp().run()
