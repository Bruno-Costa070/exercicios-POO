from tkinter import *

class App:
    def __init__(self):
        self.janela = Tk()

        self.frame1 = Frame(self.janela, height=100, width=100, bg='black')
        self.frame1.pack(side = LEFT)
        self.frame2 = Frame(self.janela, height=100, width=100, bg='red')
        self.frame2.pack(side = LEFT)

        self.janela.mainloop()

aplicacao=App()