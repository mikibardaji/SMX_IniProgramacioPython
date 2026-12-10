"""
Salutació personalitzada: 
Crea una llista amb 4 noms d'amics. Fes un bucle for que recorri la llista i imprimeixi "Hola, [nom]!" per a cadascun.
"""

amics = ["Victor Ramos","Pedro Duran", "Carlos Gutierrez", "Vicente Pulido", "Clara Tomasetti","Victor Ramos"]

for friend in amics:
    print(f" Hola, {friend}")

for index in range(len(amics)):
    print(f" Hola pos , {amics[index]}")