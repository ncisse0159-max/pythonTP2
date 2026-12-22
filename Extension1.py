class CompteBancaire:
    def __init__(self, titulaire, solde_initial=0):
        self._titulaire = titulaire
        self.__solde = solde_initial
        self._operations = []                       # historique

    def deposer(self, montant):
        if montant > 0:
            self.__solde += montant
            self._operations.append(("dépôt", montant))
        else:
            print("Montant invalide.")

    def retirer(self, montant):
        if 0 < montant <= self.__solde:
            self.__solde -= montant
            self._operations.append(("retrait", montant))
        else:
            print("Fonds insuffisants ou montant invalide.")

    @property
    def solde(self):
        return self.__solde

    @property
    def operations(self):
        return list(self._operations)               # copie, pour protéger l'original


class CompteEpargne(CompteBancaire):
    def __init__(self, titulaire, solde_initial=0, taux=0.03):
        super().__init__(titulaire, solde_initial)
        self.taux = taux

    def calculer_interets(self):
        return self.solde * self.taux