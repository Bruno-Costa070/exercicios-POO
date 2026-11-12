from tkinter import *

class App:
    def __init__(self):
        self.janela = Tk()

        self.frame1 = Frame(self.janela, width=200, height=150, bg="lightblue") # bg adicionado apenas para visualizar o frame
        self.frame1.bind('<Button-1>', self.tratadorDoEvento)
        self.frame1.pack()
        
        self.janela.mainloop()
      
    # O método agora está corretamente indentado dentro da classe
    def tratadorDoEvento(self, event):
        print('Você Clicou na Posição', event.x, event.y)

aplicacao = App()