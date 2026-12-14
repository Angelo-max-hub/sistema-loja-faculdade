import flet as ft

@ft.control
class CardProduto(ft.Card):
    nome: str = "Produto"
    preco: float = 0
    caminho_imagem: str = "ID da imagem."
    expand: bool | int | None = 1

    def init(self):
        self.content = ft.Container(
                padding=5,
                bgcolor= ft.Colors.BLUE_500,
                border_radius= ft.BorderRadius.all(20),
                content= ft.Column(
                    horizontal_alignment= ft.CrossAxisAlignment.CENTER,
                    spacing=10,
                    expand=self.expand,
                    controls= [
                        ft.Text(f"{self.nome}: R$ {self.preco:.2f}", weight= ft.FontWeight.BOLD, size=18, expand=1, 
                                text_align=ft.TextAlign.CENTER,
                                color= ft.Colors.BLACK),
                        ft.Image(self.caminho_imagem, expand=5),
                        ft.FilledButton("Mais detalhes.", expand=1)
                        ])
                    )
