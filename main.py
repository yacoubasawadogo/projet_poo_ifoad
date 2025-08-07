from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text
from rich.prompt import Prompt

from restaurant import Restaurant, avancer_temps, afficher_statut, SAVE_FILE
from plat import Plat
from serveur import Serveur
from cuisinier import Cuisinier
from restaurant_table import RestaurantTable

console = Console()

def gerer_menu_interface(restaurant: Restaurant):
    """Gère l'interface de gestion du menu."""
    while True:
        console.print(Panel("[bold yellow]Gestion du Menu[/bold yellow]", style="bold magenta"))
        console.print(Text("1. Ajouter un plat", style="green"))
        console.print(Text("2. Afficher le menu", style="cyan"))
        console.print(Text("3. Modifier un plat", style="yellow"))
        console.print(Text("4. Supprimer un plat", style="red"))
        console.print(Text("5. Retour au menu principal", style="bold"))
        
        choix = console.input("[bold]Votre choix: [/bold]")
        
        if choix == '1':
            nom_plat = Prompt.ask("[bold cyan]Nom du plat[/bold cyan]")
            try:
                prix_plat_str = Prompt.ask("[bold cyan]Prix du plat[/bold cyan]", default="0.0")
                prix_plat = float(prix_plat_str)
                temps_prep_str = Prompt.ask("[bold cyan]Temps de préparation (en minutes)[/bold cyan]", default="10")
                temps_prep = int(temps_prep_str)
                nouveau_plat = Plat(nom_plat, prix_plat, temps_prep)
                restaurant.menu.ajouter_plat(nouveau_plat)
                console.print(f"[bold green]Le plat '{nom_plat}' (Code: {nouveau_plat.code}) a été ajouté au menu.[/bold green]")
            except ValueError:
                console.print("[bold red]Erreur: Les valeurs saisies ne sont pas valides.[/bold red]")
        elif choix == '2':
            restaurant.menu.afficher_menu()
        elif choix == '3':
            code_plat = Prompt.ask("[bold cyan]Code du plat à modifier (ex: PLAT1)[/bold cyan]")
            if code_plat in restaurant.menu.plats:
                try:
                    nouveau_prix_str = Prompt.ask("[bold cyan]Nouveau prix[/bold cyan]", default=str(restaurant.menu.plats[code_plat].prix))
                    nouveau_prix = float(nouveau_prix_str)
                    nouveau_temps_str = Prompt.ask("[bold cyan]Nouveau temps de préparation[/bold cyan]", default=str(restaurant.menu.plats[code_plat].temps_preparation))
                    nouveau_temps = int(nouveau_temps_str)
                    restaurant.menu.modifier_plat(code_plat, nouveau_prix, nouveau_temps)
                except ValueError:
                    console.print("[bold red]Erreur: Les valeurs saisies ne sont pas valides.[/bold red]")
            else:
                console.print(f"[bold red]Erreur: Le plat avec le code '{code_plat}' n'existe pas au menu.[/bold red]")
        elif choix == '4':
            code_plat = Prompt.ask("[bold cyan]Code du plat à supprimer (ex: PLAT1)[/bold cyan]")
            restaurant.menu.retirer_plat(code_plat)
        elif choix == '5':
            break
        else:
            console.print("[bold red]Choix invalide. Veuillez réessayer.[/bold red]")

def gerer_employes_interface(restaurant: Restaurant):
    """Gère l'interface de gestion des employés."""
    while True:
        console.print(Panel("[bold yellow]Gestion des Employés[/bold yellow]", style="bold magenta"))
        console.print(Text("1. Ajouter un employé", style="green"))
        console.print(Text("2. Afficher les employés", style="cyan"))
        console.print(Text("3. Modifier un employé", style="yellow"))
        console.print(Text("4. Supprimer un employé", style="red"))
        console.print(Text("5. Retour au menu principal", style="bold"))
        
        choix = console.input("[bold]Votre choix: [/bold]")
        
        if choix == '1':
            nom_employe = Prompt.ask("[bold cyan]Nom de l'employé[/bold cyan]")
            try:
                salaire_employe_str = Prompt.ask("[bold cyan]Salaire horaire[/bold cyan]", default="2500")
                salaire_employe = float(salaire_employe_str)
                poste_employe = Prompt.ask("[bold cyan]Poste (Serveur ou Cuisinier)[/bold cyan]", choices=["Serveur", "Cuisinier"], default="Serveur")
                
                if poste_employe == "Serveur":
                    nouvel_employe = Serveur(nom_employe, salaire_employe)
                else:
                    nouvel_employe = Cuisinier(nom_employe, salaire_employe)
                
                restaurant.ajouter_employe(nouvel_employe)
            except ValueError:
                console.print("[bold red]Erreur: Les valeurs saisies ne sont pas valides.[/bold red]")
        elif choix == '2':
            employes_table = Table(title="Liste des Employés", style="dim")
            employes_table.add_column("Code", style="bold", justify="right")
            employes_table.add_column("Nom", style="bold")
            employes_table.add_column("Poste", style="bold blue")
            employes_table.add_column("Salaire horaire", style="bold yellow")
            
            for employe in restaurant.employes.values():
                employes_table.add_row(employe.code, employe.nom, employe.poste, f"{employe.salaire_horaire:.2f} FCFA/h")
            
            console.print("\n")
            console.print(employes_table)
        elif choix == '3':
            code_employe = Prompt.ask("[bold cyan]Code de l'employé à modifier (ex: EMP1)[/bold cyan]")
            if code_employe in restaurant.employes:
                try:
                    nouveau_salaire_str = Prompt.ask("[bold cyan]Nouveau salaire horaire[/bold cyan]")
                    nouveau_salaire = float(nouveau_salaire_str)
                    restaurant.modifier_employe(code_employe, nouveau_salaire)
                except ValueError:
                    console.print("[bold red]Erreur: Le salaire doit être un nombre valide.[/bold red]")
            else:
                console.print(f"[bold red]Erreur: L'employé avec le code '{code_employe}' n'existe pas.[/bold red]")
        elif choix == '4':
            code_employe = Prompt.ask("[bold cyan]Code de l'employé à supprimer (ex: EMP1)[/bold cyan]")
            restaurant.retirer_employe(code_employe)
        elif choix == '5':
            break
        else:
            console.print("[bold red]Choix invalide. Veuillez réessayer.[/bold red]")


if __name__ == "__main__":
    # Tenter de charger l'état du restaurant, sinon en créer un nouveau
    mon_restaurant = Restaurant.load_state(SAVE_FILE)
    if mon_restaurant is None:
        mon_restaurant = Restaurant("Le Délice Pythonique", "123 Rue de la Programmation")
        mon_restaurant.ouvrir()

        # Initialisation par défaut si nouveau restaurant
        mon_restaurant.menu.ajouter_plat(Plat("Salade César", 1500, 10))
        mon_restaurant.menu.ajouter_plat(Plat("Steak Frites", 1800, 70))
        mon_restaurant.menu.ajouter_plat(Plat("Mousse au chocolat", 650, 5))
        mon_restaurant.menu.ajouter_plat(Plat("Poisson Pané", 2500, 15))

        mon_restaurant.ajouter_employe(Serveur("Alice", 2500))
        mon_restaurant.ajouter_employe(Cuisinier("Bob", 5000))

        mon_restaurant.ajouter_table(RestaurantTable(1, 4))
        mon_restaurant.ajouter_table(RestaurantTable(2, 2))
        mon_restaurant.ajouter_table(RestaurantTable(3, 4))
    else:
        mon_restaurant.simulation_en_cours = True # S'assurer que la simulation est active après le chargement
        console.print(Panel(f"Le restaurant [bold]{mon_restaurant.nom}[/bold] a repris ses activités!", title="Reprise", style="bold green"))


    # Boucle principale interactive
    while mon_restaurant.simulation_en_cours:
        console.print(Panel("[bold yellow]Menu Principal[/bold yellow]", style="bold blue"))
        console.print(Text("1. Avancer le temps (minutes)", style="green"))
        console.print(Text("2. Afficher le statut du restaurant", style="cyan"))
        console.print(Text("3. Gérer le menu", style="magenta"))
        console.print(Text("4. Gérer les employés", style="yellow"))
        console.print(Text("5. À propos du restaurant", style="blue"))
        console.print(Text("6. Fin de journée (fermer le restaurant)", style="red"))
        console.print(Text("7. Sauvegarder l'état (sans fermer)", style="purple")) # Nouvelle option
        
        choix = console.input("[bold]Votre choix: [/bold]")

        if choix == '1':
            try:
                minutes = int(console.input("[bold]Nombre de minutes à avancer: [/bold]"))
                avancer_temps(mon_restaurant, minutes)
            except ValueError:
                console.print("[bold red]Erreur: Entrée invalide. Veuillez saisir un nombre entier.[/bold red]")
        elif choix == '2':
            afficher_statut(mon_restaurant)
        elif choix == '3':
            gerer_menu_interface(mon_restaurant)
        elif choix == '4':
            gerer_employes_interface(mon_restaurant)
        elif choix == '5':
            mon_restaurant.afficher_a_propos()
        elif choix == '6':
            mon_restaurant.fermer() # Sauvegarde automatique à la fermeture
        elif choix == '7': # Nouvelle option de sauvegarde manuelle
            mon_restaurant.save_state(SAVE_FILE)
        else:
            console.print("[bold red]Choix invalide. Veuillez réessayer.[/bold red]")
