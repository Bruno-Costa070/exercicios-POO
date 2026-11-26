import sqlite3

con = sqlite3.connect('banco.db')
sql = con.cursor()

sql.execute("SELECT * FROM teste")

registros = sql.fetchall()

print(type(registros))
print(registros)
print(registros[1])

for reg in registros:
    print(f'Nome: {reg[0]} | Telefone: {reg[1]}')