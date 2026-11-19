import pickle

class Aluno:
    def __init__(self):
        pass
    
aluno1 = Aluno()
aluno1.nome = 'Ricardo'
aluno1.nota1 = 6.0
aluno1.nota2 = 7.0
aluno1.nota3 = 8.0
aluno1.nota4 = 9.0

arq = open('aluno1.bin','wb')
pickle.dump(aluno1,arq)
