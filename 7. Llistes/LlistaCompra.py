'''
Comença amb una llista buida compra = [].
 Demana productes a l'usuari dins d'un bucle while fins que escrigui 'fi' i 
afegeix-los amb append(). Després: 
a) Ordena la llista alfabèticament amb sort(). 
b) Mostra la llista numerada. 
c) Demana un producte que ja s'hagi comprat, comprova si és a la llista (in) i esborra'l amb remove()
'''
compra = []
producto = "" # Inicialitzem perque pugui entrar al bucle
numProducto = 1 # porto un contador, no es necesari, però per ficar una cosa més que ens pot ser uti.l
while (producto.upper() != "FI"): 
    producto = input(f"Que producto vas a comprar {numProducto}? ")
    if (producto.upper() != "FI"):
        compra.append(producto)
        numProducto += 1

print(compra)
compra.sort()

for i in range(len(compra)):
    print(f" {i+1}. {compra[i]}") # La i comença per 0, i per que el primer de la llista es mostri un 1, l'augmentem amb 1
    # de tal manera que 0+1 = 1 al moment d'imprimir es veura el 1 (encara que la i seguirà valen 0)

print(compra)
borrar = ""
while (borrar.upper() != "FINAL"):
        
    borrar = input("que producto compraste ya")
    if borrar in compra:
        compra.remove(borrar)
    else:
        print(f"El producto {borrar} no esta en la lista")

print(compra)