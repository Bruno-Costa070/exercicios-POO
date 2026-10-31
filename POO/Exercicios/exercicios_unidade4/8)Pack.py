from tkinter import *

class App:
    def __init__(self):
        self.janela = Tk()
        self.janela.geometry('500x500')
        self.janela.title('Posicionamento com Pack')

        self.frame1 = Frame(self.janela)
        self.frame1['height']=300
        self.frame1['width']=300
        self.frame1.pack()

        self.texto1 = Label(self.frame1)
        self.texto1['text']='Bruno Costa'
        self.texto1['bg']='black'
        self.texto1['fg']='green'
        self.texto1['font']=('Arial','20','bold')
        self.texto1.pack(side = LEFT)

        self.botao1 = Button(self.frame1)
        self.botao1['text']='Clique Aqui'
        self.botao1['font']=('Verdana','20','bold')
        self.botao1['bg']='yellow'
        self.botao1['fg']='blue'
        self.botao1.pack(side = LEFT)

        self.janela.mainloop()

page=App()