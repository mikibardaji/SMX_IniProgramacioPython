"""
Filtre d'aprovats: Utilitzant una llista amb 
diverses notes numèriques, mostra per pantalla 
només les notes que siguin iguals o superiors a 5.
"""

notes = [7.5, 2.5, 8, 4, 5.5, 9, 6, 3]
APROVAT = 5

for note in notes:
    if note >= APROVAT:
        print(f"Notes aprovades... {note}")

for index in range(len(notes)):
    #if (index >= APROVAT): Aixo es la posició no el contingut
    #    print(f"Notes aprovades...index")
    if (notes[index] >= APROVAT):
        print(f"Notes aprovades... {notes[index]}") 