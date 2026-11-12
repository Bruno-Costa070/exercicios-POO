from tkinter import *

class App:
    def __init__(self):
        self.janela = Tk()
        self.janela.geometry("300x200")
        
        # 1. Criação do frame1 que estava faltando
        self.frame1 = Frame(self.janela, width=200, height=100, bg='blue')
        self.frame1.pack(pady=10)
        
        # 2. Exemplo de vínculo para os métodos de hover (entrar/sair) no frame
        self.frame1.bind('<Enter>', self.entrar)
        self.frame1.bind('<Leave>', self.sair)
        
        self.botao1 = Button(self.janela, text='Aperte (Enter)')
        self.botao1.bind('<Return>', self.enter_apertado)
        self.botao1.bind('<Button-1>', self.clickBotao1) # Exemplo usando clickBotao1
        self.botao1.focus()
        self.botao1.pack(expand=True)
        
        # Botão extra para fechar (usando clickBotao2)
        self.botao2 = Button(self.janela, text='Fechar', command=self.janela.destroy)
        self.botao2.pack(pady=10)
        
        self.janela.mainloop()

    def enter_apertado(self, event):
        print('Tecla Enter Apertada.')

    def click_mouse(self, event):
        print('Eu disse apertar Enter!!! Não Clicar!!!')

    def entrar(self, event):
        self.frame1.config(bg='yellow')

    def sair(self, event):
        self.frame1.config(bg='blue')

    def clickBotao1(self, event):
        self.frame1.config(bg='red')
        
    def clickBotao2(self, event):
        self.janela.destroy()

aplicacao = App()