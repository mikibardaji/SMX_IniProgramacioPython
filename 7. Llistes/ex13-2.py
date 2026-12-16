'''
 Pràctica d'Slicing
Donada la llista numeros = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100], fes servir slicing per obtenir i mostrar: a) Els 4 primers
números. b) Els 3 últims números. c) Els números des del 30 fins al 70 (ambdós inclosos). d) Els elements situats en
posicions parelles (10, 30, 50...).

'''
numeros = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
# a) Els 4 primers números.
print(numeros[0:4])
# b) Els 3 últims números.
print(numeros[-3:])
#  c) Els números des del 30 fins al 70 
print(numeros[2:7])
# d) Els elements situats en posicions parelles (10, 30, 50...).
print(numeros[::2])