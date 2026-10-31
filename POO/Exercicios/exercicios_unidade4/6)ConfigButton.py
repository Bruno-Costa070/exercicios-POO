from tkinter import *

class App:
    def __init__(self):
        self.janela = Tk()
        self.janela.geometry('500x500')
        self.janela.title('Botão Colorido')

        self.frame1 = Frame(self.janela)
        self.frame1['bg']='white'
        self.frame1['height']=400
        self.frame1['width']=300
        self.frame1.pack()

        self.botao1 = Button(self.frame1)
        self.botao1['text']='Clique Aqui'
        self.botao1['font']=('Verdana','20','bold')
        self.botao1['bg']='yellow'
        self.botao1['fg']='blue'
        self.botao1.pack()

        self.janela.mainloop()

page=App()