import random
import json
from menu import Menu
from plat import Plat
from restaurant_table import RestaurantTable
from employe import Employe
from serveur import Serveur
from cuisinier import Cuisinier
from client import Client
from commande import Commande
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text
from typing import Union, Any

console = Console()

# Nom du fichier de sauvegarde (doit être le même que dans main.py)
SAVE_FILE = "restaurant_state.json"

class Restaurant:
    """Classe principale représentant le restaurant."""
    def __init__(self, nom, adresse, heures_ouverture="08:00 - 22:00"):
        self.nom = nom
        self.adresse = adresse
        self.heures_ouverture = heures_ouverture
        self.caisse = 0.0
        self.menu = Menu()
        self.tables = []
        self.employes = {} # Dictionnaire {code_employe: objet_employe}
        self.simulation_en_cours = False
        self.temps_actuel = 0
        self.id_client_counter = 0

    def ouvrir(self):
        """Démarre la simulation du restaurant."""
        self.simulation_en_cours = True
        console.print(Panel(f"Le restaurant [bold]{self.nom}[/bold] est maintenant [green]ouvert[/green]!", title="Bienvenue", style="bold green"))
        console.print("Heure de début: 00h00")

    def fermer(self):
        """Arrête la simulation."""
        self.simulation_en_cours = False
        console.print(Panel(f"Le restaurant [bold]{self.nom}[/bold] est maintenant [red]fermé[/red].", title="Fin de journée", style="bold red"))
        self.generer_rapport_journalier()

    def ajouter_employe(self, employe: Employe):
        """Ajoute un employé à la liste du personnel."""
        self.employes[employe.code] = employe
        console.print(f"[bold]✨ {employe.nom}[/bold] (Code: {employe.code}) a été embauché en tant que {employe.poste}.")

    def retirer_employe(self, code_employe: str):
        """Retire un employé de la liste du personnel en utilisant son code."""
        if code_employe in self.employes:
            employe_a_retirer = self.employes[code_employe]
            del self.employes[code_employe]
            console.print(f"[bold red]L'employé '{employe_a_retirer.nom}' (Code: {employe_a_retirer.code}) a été retiré.[/bold red]")
        else:
            console.print(f"[bold red]Erreur: L'employé avec le code '{code_employe}' n'existe pas.[/bold red]")

    def modifier_employe(self, code_employe: str, nouveau_salaire: float):
        """Modifie le salaire d'un employé en utilisant son code."""
        if code_employe in self.employes:
            employe_a_modifier = self.employes[code_employe]
            employe_a_modifier.salaire_horaire = nouveau_salaire
            console.print(f"[bold green]Le salaire de '{employe_a_modifier.nom}' (Code: {employe_a_modifier.code}) a été mis à jour à {nouveau_salaire} FCFA/h.[/bold green]")
        else:
            console.print(f"[bold red]Erreur: L'employé avec le code '{code_employe}' n'existe pas.[/bold red]")


    def ajouter_table(self, table: RestaurantTable):
        """Ajoute une table au restaurant."""
        self.tables.append(table)
        console.print(f"[bold]🍽️ La table {table.numero}[/bold] (capacité: {table.capacite}) a été installée.")

    def trouver_serveur_libre(self) -> Union[Serveur, None]:
        """Trouve le serveur avec le moins de tables assignées."""
        serveurs = [e for e in self.employes.values() if isinstance(e, Serveur)]
        if not serveurs:
            return None
        return min(serveurs, key=lambda s: len(s.tables_assignees))

    def trouver_cuisinier_libre(self) -> Union[Cuisinier, None]:
        """Trouve le cuisinier avec le moins de commandes."""
        cuisiniers = [e for e in self.employes.values() if isinstance(e, Cuisinier)]
        if not cuisiniers:
            return None
        return min(cuisiniers, key=lambda c: len(c.commandes_en_preparation))

    def generer_rapport_journalier(self):
        """Génère un rapport de fin de journée."""
        couts_salaires = sum(e.salaire_horaire * (self.temps_actuel / 60) for e in self.employes.values())
        
        rapport_table = Table(style="bold blue")
        rapport_table.title = "Rapport Journalier"
        rapport_table.add_column("Indicateur", style="bold")
        rapport_table.add_column("Valeur", style="bold yellow")
        
        # Formatage de la durée de la simulation
        total_minutes = self.temps_actuel
        heures = total_minutes // 60
        minutes = total_minutes % 60
        duree_str = f"{heures}h {minutes}min"

        rapport_table.add_row("Durée de la simulation", duree_str)
        rapport_table.add_row("Chiffre d'affaires total", f"{self.caisse:.2f} FCFA")
        rapport_table.add_row("Coût total des salaires", f"{couts_salaires:.2f} FCFA")
        
        console.print("\n")
        console.print(rapport_table)

        # Affichage des gains par employé
        employe_gains_table = Table(style="bold green")
        employe_gains_table.title = "Gains des Employés"
        employe_gains_table.add_column("Code Employé", style="bold")
        employe_gains_table.add_column("Nom", style="cyan")
        employe_gains_table.add_column("Poste", style="magenta")
        employe_gains_table.add_column("Gains (FCFA)", style="yellow")

        for employe in self.employes.values():
            gains = employe.salaire_horaire * (self.temps_actuel / 60)
            employe_gains_table.add_row(employe.code, employe.nom, employe.poste, f"{gains:.2f}")
        
        console.print("\n")
        console.print(employe_gains_table)
    
    def afficher_a_propos(self):
        """Affiche les informations du restaurant."""
        panel_content = Text(f"Nom: {self.nom}\n"
                             f"Adresse: {self.adresse}\n"
                             f"Heures d'ouverture: {self.heures_ouverture}",
                             justify="center")
        console.print(Panel(panel_content, title="À Propos du Restaurant", style="bold green"))

    def save_state(self, filename: str):
        """Sauvegarde l'état actuel du restaurant dans un fichier JSON."""
        # Collecter tous les clients et commandes actifs pour la sauvegarde
        all_clients_to_save = {}
        all_commands_to_save = {}
        
        for table in self.tables:
            if table.client:
                all_clients_to_save[table.client.id] = table.client.to_dict()
            if table.commande_actuelle:
                all_commands_to_save[table.commande_actuelle.id] = table.commande_actuelle.to_dict()

        data = {
            "restaurant_info": {
                "nom": self.nom,
                "adresse": self.adresse,
                "heures_ouverture": self.heures_ouverture,
                "caisse": self.caisse,
                "temps_actuel": self.temps_actuel,
                "id_client_counter": self.id_client_counter,
                "employe_next_code": Employe._next_code,
                "plat_next_code": Plat._next_code,
                "commande_next_id": Commande._next_id # Sauvegarder le compteur de commande
            },
            "menu": self.menu.to_dict(), # Utilise la méthode to_dict() du Menu
            "employes": [employe.to_dict() for employe in self.employes.values()],
            "tables": [table.to_dict() for table in self.tables], # Utilise la méthode to_dict() de RestaurantTable
            "clients_actifs": list(all_clients_to_save.values()), # Sauvegarder les clients actifs
            "commandes_actives": list(all_commands_to_save.values()) # Sauvegarder les commandes actives
        }
        
        try:
            with open(filename, "w") as f:
                json.dump(data, f, indent=4)
            console.print(f"[bold green]État du restaurant sauvegardé dans '{filename}'.[/bold green]")
        except IOError as e:
            console.print(f"[bold red]Erreur lors de la sauvegarde: {e}[/bold red]")

    @classmethod
    def load_state(cls, filename: str) -> Union['Restaurant', None]:
        """Charge l'état du restaurant depuis un fichier JSON."""
        try:
            with open(filename, "r") as f:
                data = json.load(f)
            console.print(f"[bold green]État du restaurant chargé depuis '{filename}'.[/bold green]")

            # Recréer l'objet Restaurant
            restaurant_info = data["restaurant_info"]
            restaurant = cls(
                restaurant_info["nom"],
                restaurant_info["adresse"],
                restaurant_info["heures_ouverture"]
            )
            restaurant.caisse = restaurant_info["caisse"]
            restaurant.temps_actuel = restaurant_info["temps_actuel"]
            restaurant.id_client_counter = restaurant_info["id_client_counter"]
            
            # Restaurer les compteurs de codes et d'ID
            Employe._next_code = restaurant_info.get("employe_next_code", 1)
            Plat._next_code = restaurant_info.get("plat_next_code", 1)
            Commande._next_id = restaurant_info.get("commande_next_id", 1)

            # Restaurer le menu
            restaurant.menu = Menu.from_dict(data["menu"])

            # Restaurer les employés
            for employe_data in data["employes"]:
                employe = Employe.from_dict(employe_data)
                restaurant.employes[employe.code] = employe

            # Reconstruire les clients actifs
            loaded_clients = {c_data["id"]: Client.from_dict(c_data) for c_data in data.get("clients_actifs", [])}

            # Reconstruire les commandes actives (nécessite les plats et clients déjà chargés)
            loaded_commands = {}
            for cmd_data in data.get("commandes_actives", []):
                cmd = Commande.from_dict(cmd_data, loaded_clients, restaurant.menu.plats)
                loaded_commands[cmd.id] = cmd

            # Restaurer les tables et re-lier les serveurs, clients et commandes
            for table_data in data["tables"]:
                table = RestaurantTable.from_dict(table_data)
                
                # Re-lier le serveur assigné
                if table_data.get("serveur_assigne_code"):
                    serveur_code = table_data["serveur_assigne_code"]
                    if serveur_code in restaurant.employes and isinstance(restaurant.employes[serveur_code], Serveur):
                        serveur = restaurant.employes[serveur_code]
                        table.serveur_assigne = serveur
                        serveur.tables_assignees.append(table) # Re-lier la table au serveur

                # Re-lier le client
                if table_data.get("client_id") in loaded_clients:
                    table.client = loaded_clients[table_data["client_id"]]
                
                # Re-lier la commande actuelle
                if table_data.get("commande_actuelle_id") in loaded_commands:
                    table.commande_actuelle = loaded_commands[table_data["commande_actuelle_id"]]
                    # S'assurer que la commande pointe vers la bonne table reconstruite
                    table.commande_actuelle.table = table 

                restaurant.tables.append(table)
            
            return restaurant

        except FileNotFoundError:
            console.print(f"[yellow]Aucun fichier de sauvegarde '{filename}' trouvé. Initialisation d'un nouveau restaurant.[/yellow]")
            return None
        except json.JSONDecodeError as e:
            console.print(f"[bold red]Erreur de lecture du fichier de sauvegarde JSON: {e}[/bold red]")
            return None
        except Exception as e:
            console.print(f"[bold red]Erreur inattendue lors du chargement de l'état: {e}[/bold red]")
            return None

# Fonctions de simulation et d'affichage (déplacées ici car elles opèrent sur l'objet Restaurant)
def avancer_temps(restaurant: Restaurant, minutes: int):
    """Avance la simulation de X minutes."""
    console.print(f"\n[bold green]-- SIMULATION: Avancement du temps de {minutes} minutes --[/bold green]")
    
    restaurant.temps_actuel += minutes
    heures = restaurant.temps_actuel // 60
    mins = restaurant.temps_actuel % 60
    heure_simulee = f"{heures:02d}h{mins:02d}"
    console.print(f"Heure actuelle: [bold yellow]{heure_simulee}[/bold yellow]")

    # Logique d'arrivée de nouveaux clients
    if random.random() < minutes / 100: # Probabilité d'arrivée de clients
        groupe_taille = random.randint(1, 4)
        table_libre = next((t for t in restaurant.tables if t.statut == "libre" and t.capacite >= groupe_taille), None)
        
        if table_libre:
            restaurant.id_client_counter += 1
            nouveau_client = Client(restaurant.id_client_counter, groupe_taille)
            table_libre.occuper(nouveau_client)
            
            # Assigner un serveur et prendre la commande
            serveur = restaurant.trouver_serveur_libre()
            if serveur:
                serveur.tables_assignees.append(table_libre)
                table_libre.serveur_assigne = serveur
                serveur.taches.append(("prendre_commande", (table_libre, nouveau_client, restaurant.menu)))
        else:
            console.print("[yellow]Pas de table libre pour les nouveaux clients, ils sont partis.[/yellow]")

    # Les employés travaillent
    for employe in restaurant.employes.values():
        if isinstance(employe, Serveur):
            result = employe.travailler(minutes)
            if result:
                # Si le serveur a pris une commande, l'envoyer en cuisine
                cuisinier = restaurant.trouver_cuisinier_libre()
                if cuisinier:
                    cuisinier.recevoir_commande(result)

        elif isinstance(employe, Cuisinier):
            commande_terminee_id = employe.travailler(minutes)
            if commande_terminee_id:
                # Trouver la commande et le serveur pour servir
                for table in restaurant.tables:
                    if table.commande_actuelle and table.commande_actuelle.id == commande_terminee_id:
                        console.print(f"[bold green]Commande {commande_terminee_id} est prête à être servie.[/bold green]")
                        serveur = table.serveur_assigne
                        if serveur:
                            serveur.taches.append(("servir_plats", (table.commande_actuelle,)))
                        break
    
    # Process payments for tables "en attente de paiement"
    for table in restaurant.tables:
        if table.statut == "en attente de paiement" and table.commande_actuelle:
            serveur = table.serveur_assigne # Use the assigned server
            if serveur and ("encaisser_paiement", (table.commande_actuelle, restaurant)) not in serveur.taches:
                serveur.taches.append(("encaisser_paiement", (table.commande_actuelle, restaurant)))
                console.print(f"[bold yellow]Table {table.numero} est prête à payer. Serveur {serveur.nom} est assigné pour encaisser.[/bold yellow]")
            elif not serveur:
                console.print(f"[bold red]Attention: Table {table.numero} est prête à payer mais n'a pas de serveur assigné![/bold red]")

    # Gérer les tables sales
    for table in restaurant.tables:
        if table.statut == "sale":
            console.print(f"[italic]Nettoyage de la table {table.numero}...[/italic]")
            table.liberer()

    
def afficher_statut(restaurant: Restaurant):
    """Affiche le statut actuel du restaurant en utilisant des tableaux Rich."""
    console.print(f"\n[bold blue]-- Statut du restaurant --[/bold blue]")
    
    # Formatage de la durée de la simulation
    total_minutes = restaurant.temps_actuel
    heures = total_minutes // 60
    minutes = total_minutes % 60
    duree_str = f"{heures:02d}h{minutes:02d}"

    console.print(f"Heure actuelle: [bold yellow]{duree_str}[/bold yellow] | Caisse actuelle: [bold green]{restaurant.caisse:.2f} FCFA[/bold green]")
    
    table_status = Table(style="dim")
    table_status.title = "Tables"
    table_status.add_column("Numéro", style="bold", justify="right")
    table_status.add_column("Capacité", style="dim", justify="right")
    table_status.add_column("Statut", style="bold")
    table_status.add_column("Info Client", style="italic")
    table_status.add_column("Commande", style="cyan")

    for table in restaurant.tables:
        client_info = f"({table.client.nombre_personnes} personnes)" if table.client else "N/A"
        commande_info = f"#{table.commande_actuelle.id} ({table.commande_actuelle.statut})" if table.commande_actuelle else "Aucune"
        status_color = "green" if table.statut == "libre" else "red" if table.statut == "occupée" else "yellow" if table.statut == "en attente de paiement" else "grey"
        table_status.add_row(
            str(table.numero),
            str(table.capacite),
            Text(table.statut, style=status_color),
            client_info,
            commande_info
        )
    console.print("\n")
    console.print(table_status)

    employes_table = Table(style="dim")
    employes_table.title = "Employés"
    employes_table.add_column("Code", style="bold", justify="right")
    employes_table.add_column("Nom", style="bold")
    employes_table.add_column("Poste", style="bold blue")
    employes_table.add_column("Salaire horaire", style="bold yellow")
    
    for employe in restaurant.employes.values():
        employes_table.add_row(employe.code, employe.nom, employe.poste, f"{employe.salaire_horaire:.2f} FCFA/h")
        
    console.print("\n")
    console.print(employes_table)
