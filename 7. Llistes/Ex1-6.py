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

"""
Convidats a la festa: Crea una llista buida anomenada convidats. 
Demana 3 noms a l'usuari amb input() i afegeix-los a la llista un per un amb .append(). 
Al final, mostra la llista completa. Un cop feta la llista, et truquen que el teu millor amic Jason Duval, 
vol venir a la festa i has de fer lloc, canvia’l automàticament, pel segon convidat de la llista.
"""
convidats = []
amigo = input("Introduce nombre de amigo? ")
convidats.append(amigo)
amigo = input("Introduce segundo nombre de amigo) ")
convidats.append(amigo)
amigo = input("Introduce tercer nombre de amigo? ")
convidats.append(amigo)
print(convidats)
convidats[1] = "Jason Duval"
print("Con jason la lista es " , convidats)
"""
Cua del súper: Tens la llista cua = ["Anna", "Marc", "Laia", "Pau"]. 
L'Anna ja ha pagat (elimina-la amb .pop(0)), arriba en "Jordi" al final de la cua, 
i la "Laia" marxa perquè s'ha deixat la cartera (elimina-la amb .remove()). 
Mostra com queda la cua.
"""
cua = ["Anna", "Marc", "Laia", "Pau"]
print(cua)
cua.pop(0)
print("Ana ha pagado.. ", cua)
#cua.insert(3,"Jordi")
cua.append("Jordi")
print("Jordi se pone a la cola.. ", cua)
cua.remove("Laia")
print("Laia  se ha ido de la cola.. ", cua)
"""
El colat: A partir de la llista podis = ["Or", "Bronze"], 
utilitza .insert() per col·locar "Plata" a la posició correcta.
"""
podis = ["Or", "Bronze"]
podis.insert(1,"Plata")
print(podis)
