from tkinter import *

class App:
    def __init__(self):
        self.janela = Tk()

        self.figura1Carregada = PhotoImage(file='tsi.png')

        self.figura1 = Label(self.janela, image=self.figura1Carregada)
        self.figura1.pack()

        self.janela.mainloop()

aplicacao=App()