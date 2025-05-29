lista = ['china', 'portugal', 'londrina']

print(lista)
print(sorted(lista))
#reverse=True inverte pra ser em ordem alfabetica ao contrario
print(sorted(lista, reverse=True))


print('essa é a lista original:')
print(lista)

print('essa é a lista modificada')
#append adiciona no ultimo lugar da lista
lista.append('japão')
print(lista)
lista.pop()
print(lista)
