from pathlib import Path
import random
import os
import time

# Cria uma pasta fixa no sistema
path = Path("/home/gabriel/Temp/Wallpapers")
path.mkdir(parents=True, exist_ok=True)

# Entra na pasta criada
os.chdir(path)

# Mostra em qual pasta eu estou agora (Apenas para teste)
print(Path.cwd())

# O programa percorre todos os itens dentro da pasta "Wallpapers" e insere na lista "imagens" (considerar colocar um diferenciador de arquivos: Pastas, PDFs, PNGs, etc...)
picture = []

# O programa percorre todos os itens dentro da pasta "Wallpapers" e insere na lista "imagens" (considerar colocar um diferenciador de arquivos: Pastas, PDFs, PNGs, etc...)
for archive in path.iterdir():
    picture.append(archive)


while True:
    time.sleep(120)
    # Seleciona um arquivo aleatório
    chosen_image = random.choice(picture)

    # Diz o caminho da imagem (apenas para teste)
    print(chosen_image)

    # Comado para o GNOME Shell mudar os papeis de parede
    normal_mode = f"gsettings set org.gnome.desktop.background picture-uri '{chosen_image}'"
    dark_mode = f"gsettings set org.gnome.desktop.background picture-uri-dark '{chosen_image}'"

    os.system(normal_mode)
    os.system(dark_mode)







# Problema a resolver: Ao rodar o programa sem arquivos na pasta, ele retorna um erro.