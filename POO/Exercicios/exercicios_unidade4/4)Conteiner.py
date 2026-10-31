from tkinter import *

class App:
    def __init__(self):
        self.janela = Tk()
        self.janela.geometry('600x200')
        self.janela.title('Janela Azul')

        self.frame1 = Frame(self.janela)
        self.frame1['bg']='blue'
        self.frame1['height']=400
        self.frame1['width']=400
        self.frame1.pack()

        self.janela.mainloop()

page=App()