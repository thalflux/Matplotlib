class CompteBancaire:
    def __init__(self, titulaire, solde=0):
        # Attributs partagés par toute la classe
        self.titulaire = titulaire
        self.solde = solde

    def deposer(self, montant):
        # On modifie directement self.solde
        self.solde = self.solde + montant
        # (ou plus court : self.solde += montant)
        print(f"Dépôt de {montant} effectué. Nouveau solde : {self.solde}")

    def retirer(self, montant):
        # On utilise le self.solde déjà mis à jour par deposer()
        if montant <= self.solde:
            self.solde -= montant
            print(f"Retrait de {montant} effectué. Nouveau solde : {self.solde}")
        else:
            print("Fonds insuffisants !")

# Utilisation :
compte = CompteBancaire("Jean", 100)  # solde de départ : 100
compte.deposer(50)                    # self.solde passe à 150
compte.retirer(30)                    # self.solde passe à 120