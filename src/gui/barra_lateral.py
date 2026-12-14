import flet as ft

@ft.control
class BarraLateral(ft.NavigationDrawer):
    def init(self):
        self.tile_padding = ft.Padding(top=10)
        self.controls = [
                ft.NavigationDrawerDestination(
                    icon=ft.Icons.HOME,
                    label="Página inicial."
                    ),
                ft.NavigationDrawerDestination(
                    icon=ft.Icons.MONEY,
                    label= "Saldo."
                    ),
                ft.NavigationDrawerDestination(
                    label="Carrinho de compras",
                    icon=ft.Icons.SHOPPING_CART
                    ),
                ft.NavigationDrawerDestination(
                    label="Histórico",
                    icon=ft.Icons.HISTORY
                    )
                ]
