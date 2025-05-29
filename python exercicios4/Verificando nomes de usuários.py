currentUsers = ['admin', 'Hector', 'lUcAs', 'enzo', 'rogerio']
newUsers = ['hector', 'lucas', 'pedro', 'joao']


for users in newUsers:
    if users.lower() in [current.lower() for current in currentUsers]:
        print(f"o nome de usuario {users} já esta sendo usado, ultize outro nome")


    else:
        print(f"o nome de usuario {users} esta disponivel")