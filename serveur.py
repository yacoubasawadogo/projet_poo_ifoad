import random
from employe import Employe
from commande import Commande
from restaurant_table import RestaurantTable
from menu import Menu
from client import Client
from rich.console import Console
from typing import Union

console = Console()

class Serveur(Employe):
    """Représente un serveur, spécialisation d'Employe."""
    def __init__(self, nom, salaire_horaire):
        super().__init__(nom, salaire_horaire)
        self.poste = "Serveur"
        self.tables_assignees = [] # Stocke les objets RestaurantTable
        self.taches = [] # Liste de tâches à accomplir [(tache, arguments), ...]

    def travailler(self, temps_simule) -> Union[Commande, None]:
        """Simule le travail du serveur pour un certain temps.
        Traite toutes les tâches en attente dans la file.
        """
        new_commande_taken = None
        tasks_completed_indices = []

        # Itérer sur une copie des tâches pour permettre la modification de la liste originale
        for i, (nom_tache, args) in enumerate(list(self.taches)):
            if nom_tache == "prendre_commande":
                table, client, menu = args
                commande = self.prendre_commande(table, client, menu)
                new_commande_taken = commande # Stocke la nouvelle commande si prise
                tasks_completed_indices.append(i)
            
            elif nom_tache == "servir_plats":
                commande = args[0]
                self.servir_plats(commande)
                tasks_completed_indices.append(i)
            
            elif nom_tache == "encaisser_paiement":
                commande, restaurant = args
                self.encaisser_paiement(commande, restaurant)
                tasks_completed_indices.append(i)
            
            # Si d'autres types de tâches sont ajoutés, les gérer ici

        # Supprimer les tâches complétées en partant de la fin pour éviter les problèmes d'index
        for i in sorted(tasks_completed_indices, reverse=True):
            del self.taches[i]
            
        return new_commande_taken # Retourne la nouvelle commande si une a été prise, sinon None

    def prendre_commande(self, table: RestaurantTable, client: Client, menu: Menu):
        """Prend la commande d'un client à une table."""
        console.print(f"[bold green]Le serveur {self.nom} prend la commande pour la table {table.numero}.[/bold green]")
        commande = Commande(client, table)
        table.commande_actuelle = commande
        
        # Le client choisit des plats au hasard
        plats_choisis = random.sample(list(menu.plats.values()), random.randint(1, 3))
        for plat in plats_choisis:
            commande.ajouter_plat(plat)
        
        # Afficher les noms des plats commandés
        plats_noms = ", ".join([p.nom for p in plats_choisis])
        console.print(f"[italic]Client {client.id} à la table {table.numero} a commandé: {plats_noms}[/italic]")

        return commande

    def servir_plats(self, commande: Commande):
        """Sert les plats au client."""
        console.print(f"[bold cyan]Le serveur {self.nom} sert la commande pour la table {commande.table.numero}.[/bold cyan]")
        commande.statut = "servie"
        commande.table.statut = "en attente de paiement"

    def encaisser_paiement(self, commande: Commande, restaurant): # restaurant est importé dans main.py
        """Encaisser le paiement de la commande et met à jour la caisse du restaurant."""
        restaurant.caisse += commande.calculer_total()
        commande.statut = "payée"
        console.print(f"[bold yellow]Paiement encaissé pour la table {commande.table.numero}. Total: {commande.total_facture:.2f} FCFA.[/bold yellow]")
        commande.table.statut = "sale"
        commande.table.commande_actuelle = None

    def to_dict(self):
        """Convertit l'objet Serveur en dictionnaire pour la sérialisation JSON."""
        data = super().to_dict()
        # Les tables assignées sont des références circulaires, on ne stocke que les numéros
        data["tables_assignees_numeros"] = [table.numero for table in self.tables_assignees]
        # Les tâches ne sont pas persistées car elles sont transitoires
        return data
