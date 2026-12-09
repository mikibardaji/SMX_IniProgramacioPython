"""
La llista de la compra: Crea una llista amb 5 aliments. 
Mostra per pantalla el primer aliment, el tercer i l'últim (fent servir índexs negatius).
"""
listaCompra = ["Lays","Coca cola","Pepsi","Cheetos","Monster"]
print(listaCompra[0])
print(listaCompra[-5])
print(listaCompra[2])
print(listaCompra[-3])
print(listaCompra[4])
print(listaCompra[-1])
"""
Dies de la setmana: Crea una llista amb els dies feiners (dilluns a divendres). 
Mostra quants elements té la llista utilitzant la funció len().
"""
dias = ["Dilluns","Dimarts","Dimecres","Dijous","Divendres"]
print("El numero de dies laborables son ", len(dias))
"""
Canvi de plans: A partir de la llista assignatures = ["Mates", "Català", "Història", "Anglès"], 
mostrales per pantalla i 
després substitueix "Història" per "Programació" i mostra la llista actualitzada.
"""
assignatures = ["Mates", "Català", "Història", "Anglès"]
print(assignatures)
assignatures.pop(2)
assignatures.insert(2,"Programacio")
print(assignatures)
assignatures[2] = "Programació"