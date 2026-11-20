from tkinter import *

class App:
    def __init__(self):
        self.janela = Tk()
        self.janela.title('Agenda')
        self.janela.geometry('400x300')

        #Contatos Armazenados
        self.agenda = {}

        #Texto de Instrução
        self.frame1 = Frame(self.janela)
        self.frame1.pack(pady=10)
        self.frame1.pack()
        self.text0 = Label(self.frame1, text='Insira Contatos na Agenda:')
        self.text0.pack()  

        #Caixa de Digitação 1
        self.frame2 = Frame(self.janela)
        self.frame2.pack(pady=10)
        self.frame2.pack()
        self.text1 = Label(self.frame2, text='Nome: ')
        self.text1.pack(side = LEFT)
        self.caixa1 = Entry(self.frame2)
        self.caixa1.pack(side = LEFT)

        #Caixa de Digitação 2
        self.frame3 = Frame(self.janela)
        self.frame3.pack(pady=10)
        self.frame3.pack()
        self.text2 = Label(self.frame3, text='Telefone: ')
        self.text2.pack(side = LEFT)
        self.caixa2 = Entry(self.frame3)
        self.caixa2.pack(side = LEFT)

        #Botão
        self.frame4 = Frame(self.janela)
        self.frame4.pack(pady=10)
        self.frame4.pack()

        self.botao = Button(self.frame4, text='Inserir', command=self.inserirr)
        self.botao['width']= 9
        self.botao.pack(side = LEFT)

        self.janela.mainloop()

    #Função para Inserir Contatos
    def inserirr(self):
        nome = self.caixa1.get()
        telefone = self.caixa2.get()
        self.agenda[nome] = telefone
        print(self.agenda)
        self.caixa1.delete(0, END)
        self.caixa2.delete(0, END)

agenda=App()