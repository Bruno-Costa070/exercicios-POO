import sqlite3

con = sqlite3.connect('banco.db')
sql = con.cursor()

sql.execute("UPDATE teste SET telefone ='8888-8888' WHERE nome = 'Bruno'")

con.commit()
con.close()