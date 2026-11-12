try:
    x = int(input('Digite um número: '))
    y = int(input('Digite outro número: '))
    print(x/y)
except ValueError:
    print('Eu disse um número!!!')
except ZeroDivisionError:
    print('Não é possível dividir por 0')

#Um except genérico para captar qualquer exceção quando se esta testando o programa
except:
    print('Erro desconhecido')