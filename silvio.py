# 1. Entrada de dados
nome = input("Nome: ")
idade = input("Idade: ")

# 2. Escrita no arquivo (o 'with' abre e fecha automaticamente)
with open("dados.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write(f"Nome: {nome}\nIdade: {idade}\n")

# 3. Leitura e exibição
with open("dados.txt", "r", encoding="utf-8") as arquivo:
    print("\nConteúdo do arquivo:\n" + arquivo.read())