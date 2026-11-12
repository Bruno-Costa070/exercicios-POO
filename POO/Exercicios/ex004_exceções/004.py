try:
    x = int(input('Digite um número: '))
    y = int(input('Digite outro número: '))
    print(x/y)
except Exception as problema:
    print(f'Exceção Encontrada = {problema} ')
    print(f'Tipo/Classe da Exceção Encontrada = {type(problema)}')