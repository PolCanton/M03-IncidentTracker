class BotigaHacking:
    def __init__(self):
        self.inventari = {}

    def afegir_eina(self, nom, categoria, preu, nivell_seguretat=0):
        self.inventari[nom] = {
            'categoria': categoria,
            'preu': preu,           # <-- Havies oblidat aquesta coma
            'nivell': nivell_seguretat
        }

    def existeix_eina(self, nom):
        return nom in self.inventari

    # Aquest mètode ara està ben identat dins de la classe
    def comprar_eina(self, nom, nivell_agent=0):
        # 1. Verifiquem existència
        if nom not in self.inventari:
            raise Exception("L'eina no existeix a l'inventari")
        
        eina = self.inventari[nom]
        
        # 2. Implementem la Regla d'Or (Punts 2 i 3)
        if nivell_agent >= eina['nivell']:
            preu = eina['preu']
            del self.inventari[nom]
            return f"Adquisició completada: {nom} per {preu}€."
        else:
            # Aquest és l'error que esperen els tests de seguretat
            raise PermissionError("Accés Denegat")
