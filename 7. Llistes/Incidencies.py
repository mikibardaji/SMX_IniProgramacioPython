opcio = 0
incidencias = []
while opcio!=5:
    print(" 1) Afegir incidència normal")
    print(" 2) Afegir incidència urgent al principi ")
    print(" 3) Resoldre següent incidència")
    print(" 4) Veure pendents")
    print(" 5) Sortir")
    opcio = int(input("Quina opció vols? "))

    if (opcio==1):
        normal = input("Cual es la incidencia tipo normal? ")
        incidencias.append(normal)
        print(f" Se ha añadido la incidencia {normal} al final de la lista")
    elif (opcio==2):
        urgente = input("Cual es la incidencia urgente? ")
        incidencias.insert(0,urgente)
        print(f" Se ha añadido la incidencia {urgente} como prioritaria ")
    elif (opcio == 3):
        print(f" La incidencia {incidencias[0]} se va a resolver")
        incidencias.pop(0)
    elif (opcio == 4):
            for inc in incidencias:
                 print(inc)
    elif(opcio==5):
         print("Saliendo de la aplicacion")