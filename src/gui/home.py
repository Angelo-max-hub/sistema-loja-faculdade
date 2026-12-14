from pathlib import Path
import asyncio
import flet as ft
import pandas as pd
from numba import njit
from src.gui.controles_customizados.card_produto import CardProduto
import src.processamento.acesso_rapido_dados as dados

@ft.control
class Home(ft.Column):
    diretorio_imagem = dados.obter_caminho_imagem()

    # Funções de ciclo de vida do Flet.
    def init(self):
        # Descrição da interface.
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        self.margin = 10
        self.expand = True

        self.ctr_carrossel_interativo = ft.ListView(
                width=1150,
                height=450,
                align=ft.Alignment.CENTER,
                margin=10,
                auto_scroll= True,
                reverse=True,
                horizontal=True,
                controls= []
                )

        self.ctr_botao_pesquisa = ft.FloatingActionButton(icon=ft.Icons.FIND_IN_PAGE, 
                                                          on_click=self.event_btn_pesquisar)
        self.ctr_barra_pesquisa = ft.Row(
                alignment=ft.MainAxisAlignment.CENTER,
                margin= ft.Margin(top=60, bottom=50),
                controls= [
                    ft.TextField(autofocus=True, hint_text="Digite para pesquisar um produto", width=600),
                    self.ctr_botao_pesquisa
                    ]
                )


        self.ctr_produtos = ft.GridView(
                build_controls_on_demand=True,
                runs_count=5,
                )


        # Interface.
        self.controls = [
                # carrossel.
                ft.Text("Clique nos produtos para vê-los em mais detalhes", color=ft.Colors.WHITE_70, size=20),
                self.ctr_carrossel_interativo,

                # Barra de pesquisa.
                self.ctr_barra_pesquisa,

                # Produtos.
                self.ctr_produtos
                ]


    # Funções evento.
    async def event_btn_pesquisar(self, e):
        pass


    # Funções nativas de ciclo de vida do widget.
    # Usadas para carregar assicronamente as partes mais pesadas da interface gráfica.
    def did_mount(self):
        self._task = self.page.run_task(self._carregar_produtos)
        self._task2 = self.page.run_task(self._carregar_carrossel)
    def will_unmount(self):
        self._task.cancel()


    # Funções para carregamento paralelo da tela.
    async def _carregar_produtos(self):
        for nome, preco, id_imagem in dados.obter_array_produtos(
                colunas=["nome", "preco", "id_imagem"], 
                gradativo=True, 
                aleatorio=True,
                quant=10
                ):
            self.ctr_produtos.controls.append(
                    CardProduto(
                        nome= nome,
                        preco= preco,
                        caminho_imagem= (self.diretorio_imagem / id_imagem).as_posix(),
                        expand=None
                        )
                    )
            self.page.update()
            await asyncio.sleep(1)


    async def _carregar_carrossel(self):
        imagens = [
                ft.Image("imagens_produtos/relogio_view.jpg", expand=True, fit=ft.BoxFit.FILL),
                ft.Image("imagens_produtos/oculos_view.jpg", expand=True, fit=ft.BoxFit.FILL),
                ft.Image("imagens_produtos/caneca_view.jpg", expand=True, fit=ft.BoxFit.FILL),
                ft.Image("imagens_produtos/sapato_view.jpg", expand=True, fit=ft.BoxFit.FILL),
                ]
        for imagem in imagens:
            self.ctr_carrossel_interativo.controls.append(imagem)
            self.page.update()
            await asyncio.sleep(10)

