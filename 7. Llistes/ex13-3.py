''' 
Demana a l'usuari les temperatures màximes dels 7 dies de la setmana i guarda-les en una llista (pots partir d'una llista
inicialitzada [0]*7 i modificar cada posició amb un for i in range(7)). Al final mostra la llista completa, la temperatura
mitjana, la més càlida i la més freda.
'''
dies = ["lunes","martes","miercoles","jueves","viernes","sabado","domingo"]
temp = [] # llista buida
temperatura= 0
'''for dia in dies:
    temperatura = float(input(f"temperatura maxima {dia}: "))
    temp.append(temperatura)'''
temp = [23,28,39,10,26,28,29]

print(temp)
temperaturaMitja = sum(temp)/len(temp)
print(f" temperatura mita es {temperaturaMitja}")
print(f" temperatura maxima es {max(temp)}")
print(f" temperatura minima es {min(temp)}")

# es mostres els dies que han superat la temperatura recomanda al estiu 27
dies = ["lunes","martes","miercoles","jueves","viernes","sabado","domingo"]
temp = [23,28,39,10,26,28,29]
# Si quisieramos saber la temperatura maxima sin utilizar la funcióm max podriamos
# hacerlo recorriendo todas las posiciones y guardando la maxima
maxima = temp[0] # guardo la primera como la mas grande
for posicio in range(len(temp)):
    if (temp[posicio]>= 27):
        print(dies[posicio])
    if (temp[posicio]> max):
        # si la posició supera la maxima , la sobreescrivim
        max = temp[posicio]
    
print(f" La maxima es {max}")