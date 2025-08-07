from rich.console import Console
from client import Client

console = Console()

class RestaurantTable:
    """Représente une table du restaurant."""
    def __init__(self, numero, capacite):
        self.numero = numero
        self.capacite = capacite
        self.statut = "libre" # libre, occupée, sale, en attente de paiement
        self.commande_actuelle = None # Référence à l'objet Commande
        self.serveur_assigne = None # Référence à l'objet Serveur
        self.client = None # Référence à l'objet Client

    def occuper(self, client: Client):
        """Occupe la table."""
        self.statut = "occupée"
        self.client = client
        console.print(f"[bold blue]Un groupe de {client.nombre_personnes} clients s'est assis à la table {self.numero}.[/bold blue]")
        

    def liberer(self):
        """Libère la table."""
        self.statut = "libre"
        self.commande_actuelle = None
        self.serveur_assigne = None
        self.client = None
        console.print(f"[bold green]La table {self.numero} est maintenant libre.[/bold green]")

    def to_dict(self):
        """Convertit l'objet RestaurantTable en dictionnaire pour la sérialisation JSON."""
        return {
            "numero": self.numero,
            "capacite": self.capacite,
            "statut": self.statut,
            "serveur_assigne_code": self.serveur_assigne.code if self.serveur_assigne else None,
            "client_id": self.client.id if self.client else None,
            "commande_actuelle_id": self.commande_actuelle.id if self.commande_actuelle else None
        }

    @staticmethod
    def from_dict(data):
        """Crée un objet RestaurantTable à partir d'un dictionnaire."""
        table = RestaurantTable(data["numero"], data["capacite"])
        table.statut = data["statut"]
        # Les références complexes (commande_actuelle, serveur_assigne, client) seront re-liées dans Restaurant.load_state
        return table
