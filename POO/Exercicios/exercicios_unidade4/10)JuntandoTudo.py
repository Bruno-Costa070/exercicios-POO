from tkinter import *

class App:
    def __init__(self):
        self.janela = Tk()
        self.janela.geometry('400x300')
        self.janela.title('Concatenando Strings')

        #Caixa de Texto para Nome
        self.frame1 = Frame(self.janela)
        self.frame1['height']='50'
        self.frame1['width']='50'
        self.frame1.pack()

        self.texto1 = Label(self.frame1, text='Nome:')
        self.texto1.pack(side = LEFT)

        self.caixa1 = Entry(self.frame1)
        self.caixa1.pack(side = LEFT)

        #Caixa de Texto para Telefone
        self.frame2 = Frame(self.janela)
        self.frame2['height']='50'
        self.frame2['width']='50'
        self.frame2.pack()

        self.texto2 = Label(self.frame2, text='Telefone:')
        self.texto2.pack(side = LEFT)

        self.caixa2 = Entry(self.frame2)
        self.caixa2.pack(side = LEFT)

        #Container de Botão
        self.frame3 = Frame(self.janela)
        self.frame3['height']='50'
        self.frame3['width']='50'
        self.frame3.pack()

        self.botao = Button(self.frame3)
        self.botao['text']='Inserir'
        self.botao['fg']='green'
        self.botao['bg']='black'
        self.botao['font']=('Arial','12','bold')
        self.botao['command']=self.mostrarResultado
        self.botao.pack(side = BOTTOM)

        #Concatenação
        self.frame4 = Frame(self.janela)
        self.frame4['height']='50'
        self.frame4['width']='50'
        self.frame4.pack()

        self.resultado = Label(self.frame4, text="")
        self.resultado['bg']='black'
        self.resultado['fg']='green'
        self.resultado['font']=('Arial','12','bold')
        self.resultado.pack()

        self.janela.mainloop()

    def mostrarResultado(self):
        nome = self.caixa1.get()
        telefone = self.caixa2.get()
        concatenado = nome + telefone
        self.resultado['text']=concatenado

page=App()