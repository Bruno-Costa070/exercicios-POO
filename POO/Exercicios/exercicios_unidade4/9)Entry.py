from tkinter import *

class App:
    def __init__(self):
        self.janela = Tk()
        self.janela.geometry('200x100')
        self.janela.title('Exemplo - Caixa de Texto')

        self.frame1 = Frame(self.janela)
        self.frame1['height']=100
        self.frame1['width']=50
        self.frame1.pack()

        self.texto1 = Label(self.frame1, text='Nome')
        self.texto1.pack(side = LEFT)

        self.caixa1 = Entry(self.frame1)
        self.caixa1.pack(side = RIGHT)

        self.frame2 = Frame(self.janela)
        self.frame2['height']=100
        self.frame2['width']=50
        self.frame2.pack()
        
        self.texto2 = Label(self.frame2, text='Telefone')
        self.texto2.pack(side = LEFT)
        
        self.caixa2 = Entry(self.frame2)
        self.caixa2.pack(side = RIGHT)

        self.janela.mainloop()

page=App()