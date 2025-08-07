class Client:
    """Représente un client ou un groupe de clients."""
    def __init__(self, id, nombre_personnes):
        self.id = id
        self.nombre_personnes = nombre_personnes

    def to_dict(self):
        """Convertit l'objet Client en dictionnaire pour la sérialisation JSON."""
        return {
            "id": self.id,
            "nombre_personnes": self.nombre_personnes
        }

    @staticmethod
    def from_dict(data):
        """Crée un objet Client à partir d'un dictionnaire."""
        return Client(data["id"], data["nombre_personnes"])
