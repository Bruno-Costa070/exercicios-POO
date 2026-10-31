from tkinter import *

class calculadora:
    def __init__(self):
        self.janela = Tk()
        self.janela.geometry('400x300')
        self.janela.title('Calculadora 01')

        #Caixa de Digitação 1
        self.frame1 = Frame(self.janela)
        self.frame1['height']='50'
        self.frame1['width']='50'
        self.frame1.pack()

        self.valor1 = Label(self.frame1, text='Valor1 :')
        self.valor1.pack(side = LEFT)
        self.caixa1 = Entry(self.frame1)
        self.caixa1.pack(side = LEFT)

        #Caixa de Digitação 2
        self.frame2 = Frame (self.janela)
        self.frame2['height']='50'
        self.frame2['width']='50'
        self.frame2.pack()

        self.valor2 = Label(self.frame2, text='Valor2 :')
        self.valor2.pack(side = LEFT)
        self.caixa2 = Entry(self.frame2)
        self.caixa2.pack(side = LEFT)

        #Botões de Operações
        self.frame3 = Frame (self.janela)
        self.frame3['height']='50'
        self.frame3['width']='50'
        self.frame3.pack()

        self.bsoma = Button(self.frame3)
        self.bsoma['text']='+'
        self.bsoma['fg']='green'
        self.bsoma['bg']='white'
        self.bsoma['width'] = 4
        self.bsoma['height'] = 1
        self.bsoma['command']=self.somar
        self.bsoma.pack(side = LEFT)

        self.bsub = Button(self.frame3)
        self.bsub['text']='-'
        self.bsub['fg']='green'
        self.bsub['bg']='white'
        self.bsub['width'] = 4
        self.bsub['height'] = 1
        self.bsub['command']=self.subtraidor
        self.bsub.pack(side = LEFT)

        self.bmult = Button(self.frame3)
        self.bmult['text']='*'
        self.bmult['fg']='green'
        self.bmult['bg']='white'
        self.bmult['width'] = 5
        self.bmult['height'] = 1
        self.bmult['command']=self.multiplicar
        self.bmult.pack(side = LEFT)

        self.bdiv = Button(self.frame3)
        self.bdiv['text']='/'
        self.bdiv['fg']='green'
        self.bdiv['bg']='white'
        self.bdiv['width'] = 5
        self.bdiv['height'] = 1
        self.bdiv['command']=self.dividir
        self.bdiv.pack(side = LEFT)

        #Resultado da Operação
        self.frame4 = Frame(self.janela)
        self.frame4.pack()

        self.resultado = Label (self.frame4, text="=")
        self.resultado['bg']='white'
        self.resultado['fg']='green'
        self.resultado.pack(side = LEFT)

        #Botões Limpar e Sair
        self.frame5 = Frame(self.janela)
        self.frame5.pack()

        self.limpar = Button(self.frame5)
        self.limpar['text']='Limpar'
        self.limpar['fg']='green'
        self.limpar['bg']='white'
        self.limpar['width'] = 7
        self.limpar['height'] = 1
        self.limpar['command']=self.limparr
        self.limpar.pack(side = LEFT)

        self.sair = Button(self.frame5)
        self.sair['text']='Sair'
        self.sair['fg']='green'
        self.sair['bg']='white'
        self.sair['width'] = 7
        self.sair['height'] = 1
        self.sair['command']=self.sairr
        self.sair.pack(side = LEFT)


        self.janela.mainloop()

    def somar(self):
        valor1 = int(self.caixa1.get())
        valor2 = int(self.caixa2.get())
        somador = valor1 + valor2
        self.resultado['text']=somador

    def subtraidor(self):
        valor1 = int(self.caixa1.get())
        valor2 = int(self.caixa2.get())
        subtraidor = valor1 - valor2
        self.resultado['text']=subtraidor

    def multiplicar(self):
        valor1 = int(self.caixa1.get())
        valor2 = int(self.caixa2.get())
        multiplicador = valor1 * valor2
        self.resultado['text']=multiplicador

    def dividir(self):
            valor1 = int(self.caixa1.get())
            valor2 = int(self.caixa2.get())
            divisor = valor1 / valor2
            self.resultado['text']=divisor

    def limparr(self):
        self.caixa1.delete(0, END)
        self.resultado['text'] = '='

    def sairr(self):
         self.janela.destroy()
        
app=calculadora()