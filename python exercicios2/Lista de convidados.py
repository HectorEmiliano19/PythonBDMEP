convidados = ['machado', 'fernando', 'gabriel']
convidados2 = []

convidados.remove('gabriel')
convidados.append('joão')
convidados2.append('pedro')
convidados2.append('lorena')
convidados2.append('kaka')
convidados2.insert(3, 'lestor')
convidados2.insert(0, 'cor')
convidados2.append('porto')

print('vc foi convidado para minha festa ' + convidados[0])
print('vc foi convidado para minha festa ' + convidados[1])
print('vc foi convidado para minha festa ' + convidados[2])
print('achei uma mesa maior pra nos ' + convidados2.__str__())
print('vc pode convidar mais duas pessoas para o jantar ')
len(convidados2)
