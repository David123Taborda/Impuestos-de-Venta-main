from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.spinner import Spinner
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout
from src.model.calculadora_impuestos import CalculadoraImpuestos, CategoriaProducto


class CalculadoraLayout(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation='vertical', padding=10, spacing=10, **kwargs)

        # Instancia de la calculadora
        self.calc = CalculadoraImpuestos()

        # --- Entrada de valor base ---
        self.add_widget(Label(text="Valor base del producto:", size_hint_y=None, height=30))
        self.valor_input = TextInput(multiline=False, input_filter='float', hint_text="Ej: 1000.0")
        self.add_widget(self.valor_input)

        # --- Selector de categoría ---
        self.add_widget(Label(text="Seleccione una categoría:", size_hint_y=None, height=30))
        categorias = self.calc.obtener_categorias_disponibles()
        self.spinner = Spinner(text=categorias[0], values=categorias, size_hint_y=None, height=44)
        self.add_widget(self.spinner)

        # --- Botón Calcular ---
        boton = Button(text="Calcular impuestos", size_hint_y=None, height=50)
        boton.bind(on_press=self.calcular)
        self.add_widget(boton)

        # --- Área de resultados con scroll ---
        self.result_area = GridLayout(cols=1, size_hint_y=None, padding=5, spacing=5)
        self.result_area.bind(minimum_height=self.result_area.setter('height'))
        scroll = ScrollView(size_hint=(1, 1))
        scroll.add_widget(self.result_area)
        self.add_widget(scroll)

    def calcular(self, instance):
        self.result_area.clear_widgets()
        try:
            valor = float(self.valor_input.text)
            # Convertir texto del spinner a enum
            cat = None
            for c in CategoriaProducto:
                if c.value == self.spinner.text:
                    cat = c
                    break

            resultado = self.calc.calcular_impuestos(valor, cat)

            # Mostrar resultados
            self.result_area.add_widget(Label(
                text=f"Valor Base: ${resultado['valor_base']:,.2f}", size_hint_y=None, height=30))
            self.result_area.add_widget(Label(
                text=f"Categoría: {resultado['categoria']}", size_hint_y=None, height=30))
            self.result_area.add_widget(Label(
                text="--- Desglose de Impuestos ---", size_hint_y=None, height=30))

            impuestos = resultado['impuestos']
            if not any(impuestos.values()):
                self.result_area.add_widget(Label(
                    text="Exento de impuestos", size_hint_y=None, height=30))
            else:
                for imp, val in impuestos.items():
                    if val > 0:
                        self.result_area.add_widget(Label(
                            text=f"{imp}: ${val:,.2f}", size_hint_y=None, height=30))

            self.result_area.add_widget(Label(
                text=f"Total Impuestos: ${resultado['total_impuestos']:,.2f}", size_hint_y=None, height=30))
            self.result_area.add_widget(Label(
                text=f"Valor Total: ${resultado['valor_total']:,.2f}", size_hint_y=None, height=30))

        except ValueError as e:
            self.result_area.add_widget(Label(
                text=f"Error: {e}", color=(1, 0, 0, 1), size_hint_y=None, height=30))
        except Exception as e:
            self.result_area.add_widget(Label(
                text=f"Error inesperado: {e}", color=(1, 0, 0, 1), size_hint_y=None, height=30))


class CalculadoraApp(App):
    def build(self):
        self.title = "Calculadora de Impuestos de Venta"
        return CalculadoraLayout()


if __name__ == '__main__':
    CalculadoraApp().run()
