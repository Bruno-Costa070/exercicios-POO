import sqlite3

con = sqlite3.connect('banco.db')
sql = con.cursor()

nome = input('Digite um Nome: ')
telefone = input('Digite um telefone: ')

#sql.execute('CREATE TABLE teste (nome, telefone)')

sql.execute("INSERT INTO teste (nome,telefone) VALUES (?,?)",(nome, telefone))

con.commit()
con.close()