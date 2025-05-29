favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'rust',
    'phil': 'python',
    }

pessoas_pesquisa = ['Hector', 'jen', 'sarah', 'rogerio', 'edward', 'phil']

for pessoas in pessoas_pesquisa:
    if pessoas in favorite_languages:
        print(f"ola {pessoas.title()} sua linguagem favorita é {favorite_languages[pessoas]}")

    else:
        print(f"ola {pessoas.title()} vc gostaria de participar da nossa pesquisa")