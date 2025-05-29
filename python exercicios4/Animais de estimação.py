animais = {
    'pug':{
        'cor': 'branco',
        'dono': 'ronaldo'
    },

    'labrador': {
        'cor': 'marrom',
        'dono': 'jamal'
    },
    'pitbull': {
        'cor': 'preto',
        'dono': 'pietra'
    }
}

for nome, username in animais.items():
    print(f"\nRaça: {nome}")
    print(f"\tCor: {username['cor']}")
    print(f"\tDono: {username['dono']}")
