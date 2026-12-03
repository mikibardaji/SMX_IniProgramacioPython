"""
Dissenya un programa per a un videojoc RPG on el teu personatge va obrint cofres 
i guanyant objectes d'un en un. El programa ha d'anar demanant a l'usuari que introdueixi el nom de l'objecte obtingut. 
El bucle de recol·lecció s'aturarà immediatament si el jugador troba l'objecte "OFF" o si obre un total de 12 cofres (12 objectes). 
Al finalitzar, el programa ha d'indicar quants objectes ha aconseguit en total (sense comptar la paraula de tancament)
 i quants d'aquests tenien un nom de més de 5 lletres (que es consideren objectes especials) .
"""
objetosConseguidos =0
especiales = 0
cofreAbierto = ""
MAXCOFRES = 12
while cofreAbierto!="OFF" and objetosConseguidos < MAXCOFRES:
    cofreAbierto = input(f"Que has encontrado en el cofre {objetosConseguidos+1}? ")
    if (cofreAbierto!="OFF"): #si no es off es un objeto valido y lo cuento
        objetosConseguidos += 1
    # longitud de la cadena
    numeroCaracteres = len(cofreAbierto)
    if (numeroCaracteres>5):
        especiales +=1
    #aqui termina el bucle    

print(f"Has encontrado {especiales} cofres especiales del total de cofres abiertos {objetosConseguidos}")
