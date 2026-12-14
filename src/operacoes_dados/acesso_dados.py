import pandas as pd
from pathlib import Path
import os

class Armazenamento():
    # Obter caminho do diretório especial do flet assim como instrui a documentação oficial, em 
    # https://flet.dev/docs/cookbook/assets/#:~:text=import%20json,%22assets%22)
    flet_diretorio = Path(__file__).parent.parent.parent / "assets"
    flet_diretorio = Path(str(os.environ.get("FLET_ASSETS_DIR")), flet_diretorio).resolve()
    diretorio_imagem = flet_diretorio / "imagens_produtos"

    def __init__(self):

        self._caminho_armazenamento = self.flet_diretorio / "dados_produtos" / "dados.csv"
        self._categorias_disponiveis = pd.Series([
            "Roupa",
            "Ornamento",
            "Livro", 
            "Móvel",
            "Material escolar"
            ])

        self.produtos_df = self.obter_produtos()


    def obter_quantidade(self):
        return len(self.produtos_df)

    def obter_produtos(self) -> pd.DataFrame:
        """
        Retorna um dataframe com todos os dados sobre os produtos cadastrados na plataforma.
        """
        # Ler dados contidos no arquivo csv.
        self._produtos_df = pd.read_csv(self._caminho_armazenamento.as_posix())

        return self._produtos_df

    def adicionar_produto(self, nome: str, preco: float, id_imagem: str, n_estrelas: int, categoria: str):
        """
        Adiciona um novo produto, adequado para situações em que usuários vendem produtos e assim adicionam um novo à
        plataforma. Entretanto, lidar com a venda é responsabilidade de outras funções, pois esta somente atualiza os
        dados armazenados. Fora isto, também garante que os argumentos fornecidos estão corretos.
        """
        # Retornar erro se algum argumento está incorreto e não pode ser armazenado:
        imagens_disponiveis: pd.Series = self._obter_nomes_imagens()

        if not imagens_disponiveis.isin(id_imagem).any():
            raise ValueError("Não existe imagem com este id: {}".format(id_imagem))

        if not nome.isalpha():
            raise ValueError("Nomes só podem conter letras do alfabeto: {}".format(nome))

        if not (0 <= n_estrelas <= 5):
            raise ValueError("Número de estrelas deve está entre 1 e 5: {}".format(n_estrelas))

        if not self._categorias_disponiveis.isin(categoria).any():
            raise ValueError("A categoria fornecida não existe: {}".format(categoria))


        novo_indice = len(self._produtos_df)
        self._produtos_df.loc[novo_indice] = [nome, preco, id_imagem, n_estrelas, categoria]
        self._produtos_df.to_csv(self._caminho_armazenamento)


    def _obter_nomes_imagens(self) -> pd.Series:
        """
        Retorna todos os nomes das imagens disponíveis, que são as que estão no diretório especial do flet
        (assets/imagens_produtos).
        """
        nomes_imagens = os.listdir(self.diretorio_imagem)
        return pd.Series(nomes_imagens)

