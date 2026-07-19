from pathlib import Path
import os

# Cria uma pasta fixa no sistema
caminho = Path("/home/gabriel/Temp/Wallpapers")
caminho.mkdir(parents=True, exist_ok=True)

# Entra na pasta criada
os.chdir(caminho)

# Mostra em qual pasta eu estou agora (Apenas para teste)
print(Path.cwd())

# O programa percorre todos os itens dentro da pasta "Wallpapers" e insere na lista "imagens"
imagens = []

for arquivo in caminho.iterdir():
    imagens.append(arquivo)

print(imagens)
