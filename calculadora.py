import flet as ft
import math

def main(page: ft.Page):
        page.title = "Calculadora Basica"
        page.bgcolor = ft.Colors.DEEP_PURPLE_300

        titulo = ft.Text(
                "💣 Calculadora",
                size = 30,
                color = ft.Colors.DEEP_ORANGE_ACCENT_200,
                text_align="center",
                weight="blod"
        )

        nume1 = ft.TextField(
                label="Numero 1",
                width=200,
                text_style=ft.TextStyle(color=ft.Colors.AMBER_400)
        )
        nume2 = ft.TextField(
                label="Numero.2",
                width=200,
                text_style=ft.TextStyle(color=ft.Colors.YELLOW_200)

        )

        resultado = ft.Text(
                value="Resultado:  ",
                size=22,
                color=ft.Colors.LIGHT_GREEN_ACCENT_200,
                text_align="center"
        )

        info = ft.Container(
                content=ft.Text(
                        "🗨 Para el boton porcentage: el campo de arriba es el resultado bace y el de abajo es el porcentaje (%) que quieres calcular",
                        size=15,
                        color=ft.Colors.LIME_ACCENT_200,
                        text_align="center",
                        italic=True,
                        max_lines=3,
                        overflow="clip"
                ),
                alignment=ft.alignment.center,
                width=400,
                padding=5,
        )

        def mostrar_resultado(valor):
                resultado.value = f"Resultado: {valor}"
                page.update()

        def suma(e):
                try:
                        res = float(nume1.value) + float(nume2.value)
                        mostrar_resultado(res)
                except:
                        mostrar_resultado("Error")

        def resta(e):
                try:
                        res = float(nume1.value) - float(nume2.value)
                        mostrar_resultado(res)
                except: 
                        mostrar_resultado("Error")

        def multiplicacion(e):
                try:
                        res = float(nume1.value) * float(nume2.value)
                        mostrar_resultado(res)
                except:
                        mostrar_resultado("Error")

        def divicion(e):
                try:
                    if float(nume2.value) == 0:
                        mostrar_resultado("Divicion por cero")
                    else:       
                        res = float(nume1.value) / float(nume2.value)
                        mostrar_resultado(res)
                except:
                        mostrar_resultado("Error")

        def porcentaje(e):
                try:
                        res = (float(nume1.value) * float(nume2.value)) / 100
                        mostrar_resultado(res)
                except:
                       mostrar_resultado("Error")

        def raiz_cuadrada(e):
                try:
                      res1 = math.sqrt(float(nume1.value))
                      res2 = math.sqrt(float(nume2.value))
                      mostrar_resultado(f"{nume1.value}={res1:2f} {nume2.value}={res2:.2f}")
                except:
                      mostrar_resultado("Error")

        page.add(
               ft.Column(
                    [
                           ft.Row([titulo], alignment="center"),
                           ft.Row([nume1], alignment="center"),
                           ft.Row([nume2], alignment="center"),
                           ft.Row(
                               [
                                         ft.ElevatedButton("➕ Sumar", on_click=suma, width=130),
                                         ft.ElevatedButton("➖ Restar", on_click=resta, width=130),
                                         ft.ElevatedButton("✖ Multiplicar", on_click=multiplicacion, width=130),
                                  ],
                                  spacing=15,
                                  alignment="center",
                           ),
                           ft.Row(
                                  [
                                         ft.ElevatedButton("➗ Dividir", on_click=divicion, width=130),
                                         ft.ElevatedButton("📋 Porcentaje", on_click=porcentaje, width=130),
                                         ft.ElevatedButton("🌱 Raiz Cuadrada", on_click=raiz_cuadrada, width=130),
                                  ],
                                  spacing=15,
                                  alignment="center"
                           ),
                           ft.Row([resultado], alignment="center"),
                           ft.Row([info], alignment="center"),
                    ],
                    alignment="center",
                    horizontal_alignment="center",
                    expand=True,
                    spacing=15  
               )
       
            )
        
ft.app(target=main, view=ft.WEB_BROWSER)