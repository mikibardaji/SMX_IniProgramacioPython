'''
Donada la llista equips = ['PC01', 'PC02', 'PC01', 'PC03', 'PC02', 'PC04'], crea una llista nova sense elements repetits 
mantenint l'ordre d'aparició. Fes servir un bucle for, l'operador not in i el mètode append()
'''

equips = ['PC01', 'PC02', 'PC01', 'PC03', 'PC02', 'PC04', 'PC10', 'PC04']
equipsSenseRepeticio = []
for pcIndividual in equips:
    # append
    if pcIndividual not in equipsSenseRepeticio:
       equipsSenseRepeticio.append(pcIndividual)
       print(f" Se añade {pcIndividual}")      

#    if pcIndividual in equipsSenseRepeticio:
#        print(f" {pcIndividual} ya esta en la lista")
#    else:
#        equipsSenseRepeticio.append(pcIndividual)
#        print(f" Se añade {pcIndividual}")

for pc in equipsSenseRepeticio:
    print(pc)