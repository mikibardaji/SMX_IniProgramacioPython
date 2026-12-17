'''
Demana a l'usuari que introdueixi totes les notes d'un examen 
en una sola línia separades per espais (ex. '6.5 8 4.25 9 7'). 
Fes servir split() per separar-les, converteix cada element a 
float guardant-los en una llista nova, ordena-la de major a 
menor amb sort(reverse=True) i mostra el rànquing i la mitjana
'''

notas = input("Introduzca las notas del examen separadas por espacios? ")
notasSeparadas = notas.split(" ")
notasSeparadasnumericas = []
for notes in notasSeparadas:
    nota = float(notes)
    notasSeparadasnumericas.append(nota)
    print(nota)
notasSeparadasnumericas.sort(reverse=True)
print(notasSeparadasnumericas)
mitja = sum(notasSeparadasnumericas)/len(notasSeparadasnumericas)
print(f" la mitjan es {mitja}")