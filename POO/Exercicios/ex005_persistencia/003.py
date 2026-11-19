#Caso o arquivo teste.txt não exista ele é criado
#Caso o arquivo exista e o novo conteudo seja diferente, o conteudo original é apagado
arq = open ("teste.txt", "w")
arq.write ("Oi")
arq.close ()

#Lendo o arquivo "teste.txt" criado anteriormente
arquivo = open ("teste.txt", "r")
x = arquivo.read()
print(x)
arquivo.close ()


