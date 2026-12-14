import flet as ft
from src.gui.home import Home
from src.gui.barra_lateral import BarraLateral

async def main(page: ft.Page):
    page.padding = 0
    page.title = "Ornamentos."
    page.window.maximized = True
    page.theme_mode = ft.ThemeMode.DARK
    page.scroll = ft.ScrollMode.ALWAYS


    # Página inicial.
    page.add(Home())

    # Barra de navegação lateral.
    async def abrir_barra(e: ft.Event[ft.FloatingActionButton]):
        await page.show_drawer()

    page.drawer = BarraLateral()
    page.floating_action_button = ft.FloatingActionButton(icon=ft.Icons.KEYBOARD_DOUBLE_ARROW_LEFT, 
                                                          on_click=abrir_barra)
    page.floating_action_button_location = ft.FloatingActionButtonLocation.START_FLOAT
if __name__ == "__main__":
    ft.run(main, assets_dir="assets")
