'''
Demana una adreça IPv4 en format text (ex. '192.168.1.45'). Fes servir split('.') per obtenir els 4 octets. Comprova que la 
llista tingui exactament 4 elements i que tots quatre siguin números entre 0 i 255. Indica si la IP és vàlida o no.
Exemple d'execució:
Introdueix IP: 192.168.300.1
Error: l'octet 300 no és vàlid (ha d'estar entre 0 i 255).
'''

adrecaIp = input("Fica una direcció IP valida? ") #String
llistaIp = adrecaIp.split(".")
print(llistaIp)
for ipV4 in llistaIp:
    ipv4Entero = int(ipV4)
    if (ipv4Entero>=0 and ipv4Entero <= 255):
        print("Ip valida")
    else:
        print(f" ip {ipV4} no es valida")