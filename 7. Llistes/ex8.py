"""
Suma de notes: Tens la 
llista notes = [7.5, 8, 5.5, 9, 6]. 
Sense fer servir la funció sum(), fes un bucle for que sumi totes les notes i 
calculi la mitjana aritmètica. Al sortir del bucle heu de donar la mitja (suma notes/total notes)
"""
# inicializacion variables
notes = [7.5, 8, 5.5, 9, 6]
totalNotes = 0
media = 0

for i in range(len(notes)):
    #totalNotes = 0 no se inicializa en bucles
    totalNotes += notes[i]

media = totalNotes/len(notes)
print(f" Tu media es {media}")