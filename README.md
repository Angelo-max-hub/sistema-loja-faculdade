# Instale as dependências
Crie um ambiente virtual e instale as dependências. Há um arquivo *requirements.txt* para instalação fácil, 
com o comando a seguir:
```sh
mkdir .venv
python -m venv .venv
.venv/Scripts/Activate.ps1
pip install -r requirements.txt
```

# Execute o app.
Como há imagens no app, é necessário usar a flag "--assets assets", para informar ao framework onde está a pasta 
padrão onde ficam os arquivos de suporte, como imagens. Certifique-se que o ambiente virtual está ativado.
```sh
flet run --assets assets
```
