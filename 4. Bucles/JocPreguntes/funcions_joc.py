"""
mostrarPregunta1(): Mostra per pantalla una pregunta
 d'un tema lliure amb 4 opcions (a, b, c, d). 
 No ha de retornar res. Que sigui un tema que tu dominis.
"""
def mostrarPregunta():
    print("¿Cuantos mundiales de futbol tiene España? ")
    print("a) UNO")
    print("b) NINGUNO")
    print("c) CUATRO")
    print("c) DOS")

"""
recollirResposta(): Demana per pantalla "Quina opció vols? " 
i retorna el text introduït per l'usuari. 
Si l'usuari deixa el camp buit (== "" ), 
ha de tornar a preguntar fins que escrigui algun caràcter vàlid. 
També estaria bé que si posa sol espais, fos considerat buit, 
però no és obligatori.
"""
def recollirResposta():

    # print("Quina opció vols? ")
    resposta = ""
    while resposta == "":
        resposta = input("Quina opció vols no la deixis amb blanc? ")
        resposta = resposta.strip() # le quita los espacios delante y detras
        #MIENTRAS ES BLANCO SE REPITE
    return resposta

"""
encertatPregunta1(resposta): 
Rep D’ENTRADA una cadena de text (str) amb la resposta de l'usuari. 
Comprova si és correcta:
Si ho és, mostra un missatge d'encert.
Si no ho és, mostra un missatge divertit d'error, 
diferent per a cadascuna de les 3 opcions incorrectes (i un avís si introdueix una opció no vàlida).
"""
def encertatPregunta1(solucion):
    if solucion == "DOS":
        print("Muy bien lo has acertado") 
    elif solucion == "UNO":
        print("Que va ganamos en sudafrica y EEUU")
    elif solucion == "CUATRO":
        print("Cuatro tiene alemania!")
    elif solucion == "NINGUNO":
        print("Que va que no somos ANDORRA F.C.")
    else:
        print("Opción no valida")