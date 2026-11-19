import pickle

a = ['Chico', 123, 4.5]
print(a)

arq = open("minhalista.bin",'wb')
pickle.dump(a,arq)
arq.close()


arq = open("minhalista.bin", 'rb')
b = pickle.load(arq)
print(b)
arq.close()