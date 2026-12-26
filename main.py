from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label


class MiApp(App):
    def build(self):
        self.contador = 0
        layout = BoxLayout(orientation="vertical", padding=40, spacing=20)

        self.etiqueta = Label(
            text="¡Hola desde mi S25 Ultra!",
            font_size="24sp",
        )
        boton = Button(
            text="Tocar aquí",
            font_size="20sp",
            size_hint=(1, 0.25),
        )
        boton.bind(on_press=self.sumar)

        layout.add_widget(self.etiqueta)
        layout.add_widget(boton)
        return layout

    def sumar(self, instance):
        self.contador += 1
        self.etiqueta.text = f"Toques: {self.contador}"


if __name__ == "__main__":
    MiApp().run()
