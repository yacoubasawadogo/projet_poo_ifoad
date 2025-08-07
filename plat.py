class Plat:
    """Représente un plat au menu."""
    _next_code = 1

    def __init__(self, nom, prix, temps_preparation):
        self.nom = nom
        self.code = f"PLAT{Plat._next_code}"
        Plat._next_code += 1
        self.prix = prix
        self.temps_preparation = temps_preparation # en minutes

    def to_dict(self):
        """Convertit l'objet Plat en dictionnaire pour la sérialisation JSON."""
        return {
            "code": self.code,
            "nom": self.nom,
            "prix": self.prix,
            "temps_preparation": self.temps_preparation
        }

    @staticmethod
    def from_dict(data):
        """Crée un objet Plat à partir d'un dictionnaire."""
        # Ajuster _next_code pour qu'il soit supérieur au code chargé
        current_code_num = int(data["code"][4:])
        if current_code_num >= Plat._next_code:
            Plat._next_code = current_code_num + 1

        plat = Plat(data["nom"], data["prix"], data["temps_preparation"])
        plat.code = data["code"] # S'assurer que le code est correctement défini lors du chargement
        return plat
