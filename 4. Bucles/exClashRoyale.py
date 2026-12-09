# . Mercat del Botiguer a Clash Royale 
#Un jugador vol comprar una Carta Comuna (per exemple, el Cavaller) a la botiga
#Crea una funció anomenada CanviarAPlata que rebi una quantitat de monedes d'or i retorni quantes
# monedes de plata son (1 moneda d’or son 7 plata).
def CanviarAplata(monedasOr):
 MonedaPlata = monedasOr * 7 
 return MonedaPlata
"""
Crea una altra funció anomenada potComprar que rebi el preu 
d'una cartaComuna(en plata) i les monedes de plata que té el jugador. 
Ha de retornar True si en té suficients o False si no.
"""
def potComprar(CartaComuna,MonedasPlata):
 if CartaComuna <= MonedasPlata:
  return True
 else:
  return False 




# Programa principal
monedaOr = int(input("Cuantas monedas de Oro tienes?:"))
MonedaPlata = CanviarAplata(monedaOr)
print (f"Tienes {MonedaPlata} monedas de plata")
PrecioCarta = int(input("Cuanto vale la carta? "))
Resultado = potComprar(PrecioCarta,MonedaPlata)
if (Resultado==true):
 print(f"Tienes suficiente dinero para comprar la carta que valia {PrecioCarta} ")
else:
 print(f"No puedes comprar la carta porque solo tienes {MonedaPlata} monedas de plata")
print(Resultado)