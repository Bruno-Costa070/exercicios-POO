while True:
    n1 = input('Digite o primeiro número ou pare para terminar: ')
    if n1 == 'pare':
        break
    n2 = int(input('Digite o segundo número: '))
    assert n2 > 0, 'Valor deve ser maior que zero'
    resultado = int(n1) / n2
    print('O resulado da divisão é:', resultado)
print('Fim da Execução')