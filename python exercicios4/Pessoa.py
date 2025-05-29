pessoas = {
    'hector': {
        'nome': 'Hector',
        'sobrenome': 'Matos Emiliano',
        'idade': '8'
    },

    'ricardo': {
        'nome': 'Ricaro',
        'sobrenome': 'Emiliano',
        'idade': '52'
    },

    'ana paula': {
        'nome': 'Ana Paula',
        'sobrenome': 'Matos',
        'idade': '49'
    }
}

for nome, username in pessoas.items():
    print(f"\npessoas: {nome}")
    nomecompleto = f"{username['nome']} {username['sobrenome']}"
    idade = f"{username['idade']}"

    print(f"\tNome completo: {nomecompleto.title()}")
    print(f"\tIdade: {idade.title()}")