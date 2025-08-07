from client import Client
from restaurant_table import RestaurantTable
from plat import Plat
from typing import Any

class Commande:
    """Gère la commande d'une table."""
    _next_id = 1
    def __init__(self, client: Client, table: RestaurantTable):
        self.id = Commande._next_id
        Commande._next_id += 1
        self.client = client
        self.table = table
        self.plats = [] # Liste d'objets Plat
        self.statut = "en attente" # en attente, en préparation, prête, servie, payée
        self.total_facture = 0.0

    def ajouter_plat(self, plat: Plat):
        """Ajoute un plat à la commande."""
        self.plats.append(plat)
    
    def calculer_total(self):
        """Calcule le total de la commande."""
        self.total_facture = sum(plat.prix for plat in self.plats)
        return self.total_facture

    def to_dict(self):
        """Convertit l'objet Commande en dictionnaire pour la sérialisation JSON."""
        return {
            "id": self.id,
            "client_id": self.client.id if self.client else None,
            "table_numero": self.table.numero if self.table else None,
            "plat_codes": [plat.code for plat in self.plats], # Sauvegarde les codes des plats
            "statut": self.statut,
            "total_facture": self.total_facture
        }

    @staticmethod
    def from_dict(data: dict, all_clients: dict, all_plats: dict):
        """Crée un objet Commande à partir d'un dictionnaire, en re-liant les objets."""
        # Ajuster _next_id pour qu'il soit supérieur à l'ID chargé
        current_id_num = data["id"]
        if current_id_num >= Commande._next_id:
            Commande._next_id = current_id_num + 1

        client = all_clients.get(data["client_id"])
        # La table sera re-liée plus tard dans Restaurant.load_state
        commande = Commande(client, None) # Initialisation temporaire avec None pour la table
        commande.id = data["id"]
        commande.statut = data["statut"]
        commande.total_facture = data["total_facture"]
        
        # Re-lier les objets Plat
        for plat_code in data["plat_codes"]:
            if plat_code in all_plats:
                commande.plats.append(all_plats[plat_code])
        
        return commande
