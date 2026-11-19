# Abre o arquivo.txt no modo leitura
arquivo = open ('arquivo.txt', 'r')

# Lê todas as linhas do arquivo.txt e guarda em um item de lista
conteudo = arquivo.readlines()

# Pede para o usuário digitar um texto no terminal
novalinha = input("Insira uma linha em seu arquivo: ")

# Adiciona a nova linha (com quebra de linha '\n') no final da lista 'conteudo'
conteudo.append(novalinha+"\n")

# Fecha o arquivo aberto em modo leiutura
arquivo.close()

# Reabre o arquivo em modo escrita, apagando o conteúdo antigo dele
arquivo = open('arquivo.txt', 'w')

# Escreve no arquivo todas as linhas da lista 'conteudo' (antigas + nova)
arquivo.writelines(conteudo)

# Fecha e salva o arquivo após terminar de escrever
arquivo.close()