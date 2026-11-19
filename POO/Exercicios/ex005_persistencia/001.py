arq = open('arquivo.txt', 'r')

conteudo = arq.read()

print(conteudo)

print(type(conteudo))

arq.close()