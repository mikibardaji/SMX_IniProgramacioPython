'''
Defineix una llista usuaris = ['admin', 'joan', 'maria', 'laia', 'suport']. 
Demana un nom d'usuari per teclat i comprova amb
l'operador in si té permís d'accés. 
Si el té, indica en quina posició de la llista es troba recorrent-la amb range(len(usuaris)).
'''
usuaris = ['admin', 'joan', 'maria', 'laia', 'suport']
permiso = input("Ponme tu usuario de acceso: ")

if permiso in usuaris:
    print("Acceso aceptado")
else:
    print("Acceso denegado")

for indice in range(len(usuaris)):
    # print(f" A la posicio {indice} tienes {usuaris[indice]}")
    if permiso == usuaris[indice]:
        print(f"Es troba a la posició {indice}") 
