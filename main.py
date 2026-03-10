
from voiture import Voiture
from Parc import Parc

parc =  Parc(1, "123 Rue Principale", 3, [])

v1 = Voiture("ABC-123", "Toyota", "Corolla", "Rouge", 2020)
v2 = Voiture("XYZ-789", "Honda", "Civic", "Bleu", 2019)
v3 = Voiture("DEF-456", "Ford", "Focus", "Noir", 2021)
v4 = Voiture("GHI-321", "Chevrolet", "Malibu", "Blanc", 2018)


parc.entrer_voiture(v1)
parc.entrer_voiture(v2)
parc.entrer_voiture(v3)

parc.sortir_voiture("XYZ-789")


print("\nVoitures dans le parc :")
for v in parc.liste_voitures:
    print(v)