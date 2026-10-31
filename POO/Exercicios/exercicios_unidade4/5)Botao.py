from tkinter import *

class App:
    def __init__(self):
        self.janela = Tk()
        self.janela.geometry('400x200')
        self.janela.title('Botão')

        self.frame1 = Frame(self.janela)
        self.frame1['bg']='white'
        self.frame1['height']=200
        self.frame1['width']=400
        self.frame1.pack()

        self.botao1 = Button(self.frame1)
        self.botao1['text']='Clique Aqui'
        self.botao1.pack()

        self.janela.mainloop()

page=App()