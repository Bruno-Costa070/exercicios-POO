def somapositivo (a, b):
    assert a >= 0, 'a não pode ser negativo'
    assert b >= 0, 'b não pode ser negativo'
    return a + b

print(somapositivo(4, -3))