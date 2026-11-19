arquivo = open("escreve_linha.txt", "w")

for linha in range(1,6):
    arquivo.write(f"Linha: {linha}\n")
    
arquivo.close()