import json

arq = open('agenda.json','r')

agenda = json.load(arq)

print(agenda)
print(agenda['idade'])