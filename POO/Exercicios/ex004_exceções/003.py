try:
    x = int(input('Digite um número: '))
    y = int(input('Digite outro número: '))
    print(x/y)
except (ValueError, ZeroDivisionError):
    print('Tem que ser um número e não ser dividido por zero!!!')
except:
    print('Erro desconhecido')
