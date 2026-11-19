arquivo = open('arquivo.txt', 'r')
conteudo = arquivo.readlines()

#range = intervalo de 0 a..., dentro de conteudo, len = função que conta quantas linhas tem "conteudo".
for i in range(len(conteudo)):
    print(f"Linha {i}: {conteudo[i]}")

print(type(conteudo))

arquivo.close()