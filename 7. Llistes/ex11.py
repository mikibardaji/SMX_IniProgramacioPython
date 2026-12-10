"""
Persones aprovades: Crea dues llistes una 
amb alumnes i una segona amb les seves notes… 
Fes un bucle per detectar les notes mes altes de 5 
com hem fet al exercici 9, pero que et mostri el nom de l’alumne aprovat i la seva nota.

Després modifica’l perquè a partir de la selecció de la nota, afegeixi els aprovats a una llista i els suspesos a una altra  (el seu nom).
"""
alumnos = ["Victor Ramos","Pedro Duran", "Carlos Gutierrez", "Vicente Pulido", "Clara Tomasetti","Victor Ramos", "Toni Sarabia", "Adriana Dobre"]
notes = [7.5, 2.5, 8, 4, 5.5, 9, 6, 3]
APROVATS = 5
alumnosAprobados = []
alumnosSuspendidos = []

for numAlumno in range(len(alumnos)):
    if (notes[numAlumno] >= APROVATS):
        print(f" El alumno {alumnos[numAlumno]} tiene una nota de {notes[numAlumno]}")
        alumnosAprobados.append(alumnos[numAlumno])
    else:
        alumnosSuspendidos.append(alumnos[numAlumno])


print(f"Han aprobado.. {len(alumnosAprobados)}" )
for alumno in alumnosAprobados:
    print(alumno)
print("  ")
print(f"Han suspendido.. {len(alumnosSuspendidos)}" )
for alumno in alumnosSuspendidos:
    print(alumno)