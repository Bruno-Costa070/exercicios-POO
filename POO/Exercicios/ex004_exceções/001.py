try:
    numero = int(input('Digite um Número Inteiro: '))
except:
    print('Eu disse um número inteiro!!!')

# Nesse código, caso não coloquemos os blocos try e except no print de saída, o programa ira informar o valor invalido anteriormente, mas o print tentatara ser executado e dara erro
try:
    print(numero)
except:
    print('Numero não inserido')