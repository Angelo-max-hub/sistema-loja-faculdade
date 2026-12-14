from typing import Generator
import numpy as np
from src.operacoes_dados.acesso_dados import Armazenamento

def obter_quantidade_produtos():
    return Armazenamento().obter_quantidade()

def obter_dados():
    return Armazenamento().obter_produtos()

def obter_array_produtos(
        colunas = None, 
        gradativo:bool = False, 
        quant: int = 0, 
        aleatorio = True) -> np.ndarray | Generator:
    """
    Retorna os dados sobre os produtos como um array Numpy, ao invés de um dataframe pandas, pois são mais fáceis de
    iterar em loops FOR. Além disso, também permite selecionar um subconjunto das colunas.
    """
    # Obter dados dos produtos.
    produtos_df = Armazenamento().obter_produtos() 

    # Determinar colunas e requisitadas, sendo que o padrão é todas as colunas.
    if colunas is None:
        colunas = produtos_df.columns
    if quant == 0:
        quant = len(produtos_df) - 1

    dados_desejados = produtos_df.loc[:quant, colunas]

    if gradativo:
        print(quant)
        for i in range(len(dados_desejados)):
            print(i)
            yield dados_desejados.loc[i, colunas]

            if i == quant:
                break

    else:
        return dados_desejados.loc[:quant, colunas].to_numpy()

def obter_caminho_imagem():
    """
    Retorna um objeto Path (de <from pathlib import Path>) para o diretório onde estão as imagens, que por sua vez
    estão no diretório especial onde o código do app pode acessar arquivos (assets).

    O caminho só é válido quando fornecido a ft.Image, pois é relativo ao diretório especial. Em outras palavras,
    usá-lo como um caminho de diretório normal pode causar erros.
    """

    return Armazenamento.diretorio_imagem
