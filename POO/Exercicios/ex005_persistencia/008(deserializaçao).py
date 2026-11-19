import pickle
class Aluno:
    def __init__(self):
        pass

arqx = open('aluno1.bin','rb')
aluno2 = pickle.load(arqx)

print(aluno2.__dict__)
