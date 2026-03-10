class Parc :
    def __init__(self, id, adresse, capacite, liste_voitures):
        self.id = id
        self.adresse = adresse
        self.capacite = capacite
        self.liste_voitures = []

    
    def entrer_voiture(self, voiture):
        for v in self.liste_voitures:
            if v.immatriculation == voiture.immatriculation:
                print(f"La voiture avec l'immatriculation {voiture.immatriculation} est déjà présente dans le parc.") 
                return False
            if len(self.liste_voitures) < self.capacite:
                self.liste_voitures.append(voiture)
                print(f"La voiture avec l'immatriculation {voiture.immatriculation} a été ajoutée au parc.")
                return False
        

    def sortir_voiture(self, immatriculation):
        for v in self.liste_voitures:
            if v.immatriculation == immatriculation:
                self.liste_voitures.remove(v)
                print(f"La voiture avec l'immatriculation {immatriculation} a été retirée du parc.")
                return True
            print(f"Aucune voiture avec l'immatriculation {immatriculation} n'a été trouvée dans le parc.")
            return False
    

    def calculer_nombre_2_places_libre(self):
        return self.capacite - len(self.liste_voitures)



