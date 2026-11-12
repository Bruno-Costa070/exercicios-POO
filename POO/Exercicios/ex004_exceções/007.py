#Também é possivel criar/levantar uma exceção customizada
x = int(input('Digite um Número: '))
y = int(input('Digite outro Número: '))
if y == 0:
    raise ValueError('y não pode ser zero')
print(x/y)