"""
Cercador a la motxilla: 
Crea una llista amb objectes que portes a 
la motxilla (ex: ["llibreta", "estoig", "claus", "aigua"]). Demana a l'usuari quin objecte busca i digues-li si el porta a sobre o no (fent servir l'operador in).
"""
motxilla = ["llibreta", "estoig", "claus", "aigua"]
objeto = "KK" # con tal que no sea exit entrara podria ser espacios
while (objeto.upper() != "EXIT"):
    objeto = input("Que estas buscando (Exit para salir)? ")
    if (objeto.upper() == "EXIT"):
        print("Saliendo aplicación...  ")
    elif (objeto in motxilla):
        print(f"{objeto} esta en tu mochila")
    else:
        print(f"{objeto} no esta en tu mochila")