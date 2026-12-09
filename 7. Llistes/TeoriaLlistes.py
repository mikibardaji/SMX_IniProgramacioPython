# Teoria Llistes

# definir llistes 

amics = ["Victor Ramos","Pedro Duran", "Carlos Gutierrez", "Vicente Pulido", "Clara Tomasetti","Victor Ramos"]
edats = [45,44,51,48,38]

print(amics)
print(edats)
# saber quants elements llista -> len
quantsAmics = len(amics)
print(f"Amics {quantsAmics}")
#puc demanar un element per posició, per el seu index començant per 0
print(amics[2], edats[2])
# index amb negatiu comença pel final
print(amics[-3])
# retallar llistes a partir dels seus indexs
print(amics[1:3])
print("0 fins al 3 no inclos", amics[:3])
print("Desde la posició 3 ", amics[3:])
# per saber si un element es troba a la llista , es pot utilitzar in
# el metode in retorna true si es troba a la llista
amigo = "Laura Montesinos"
if amigo in amics: #true si hi és
    print(f"{amigo} es amic teu")
else:
    print(f"{amigo} no es amic teu")
#Canviar dades d'una llista
amics[-1] = "Laura Montesinos"
print(amics)
amics[1:3] = ["Ramon Murillo"]
print(amics)
# append afegeix la llista o el item al final de la que ja existeix
amics.append("Joan Sales")
print(amics)
# per afegir-lo entre mig
amics.insert(3,"Daniel Herraiz")
print(amics)
#Concatenar llistes extend
amics2 = ["pepe","Maria"]
amics.extend(amics2)
print(amics2)
#borrar remove
amics.remove("Laura Montesinos") # borra la primera ocurrencia
print("Borrada laura", amics)
#borrar per posicio pop
amics.pop(2)
print("Borrada la posició 2", amics)
# borrar tota la llista
del amics
print(amics)