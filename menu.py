from plat import Plat
from rich.table import Table
from rich.console import Console

console = Console()

class Menu:
    """Gère la carte des plats du restaurant."""
    def __init__(self):
        self.plats = {} # Dictionnaire {code_plat: objet_plat}

    def ajouter_plat(self, plat: Plat):
        """Ajoute un plat au menu."""
        self.plats[plat.code] = plat
        
    def retirer_plat(self, code_plat: str):
        """Retire un plat du menu."""
        if code_plat in self.plats:
            nom_plat = self.plats[code_plat].nom
            del self.plats[code_plat]
            console.print(f"[bold green]Le plat '{nom_plat}' (Code: {code_plat}) a été retiré du menu.[/bold green]")
        else:
            console.print(f"[bold red]Erreur: Le plat avec le code '{code_plat}' n'existe pas.[/bold red]")

    def modifier_plat(self, code_plat: str, nouveau_prix: float, nouveau_temps: int):
        """Modifie le prix et le temps de préparation d'un plat."""
        if code_plat in self.plats:
            self.plats[code_plat].prix = nouveau_prix
            self.plats[code_plat].temps_preparation = nouveau_temps
            console.print(f"[bold green]Le plat '{self.plats[code_plat].nom}' (Code: {code_plat}) a été mis à jour.[/bold green]")
        else:
            console.print(f"[bold red]Erreur: Le plat avec le code '{code_plat}' n'existe pas.[/bold red]")
        
    def afficher_menu(self):
        """Affiche tous les plats disponibles en utilisant un tableau Rich."""
        menu_table = Table(style="bold")
        menu_table.title = "Menu du restaurant"
        menu_table.add_column("Code", style="bold", justify="right")
        menu_table.add_column("Plat", style="cyan")
        menu_table.add_column("Prix", style="yellow")
        menu_table.add_column("Temps de Préparation", style="magenta")

        for plat in self.plats.values():
            temps = plat.temps_preparation
            if temps >= 60:
                heures = temps // 60
                minutes = temps % 60
                temps_str = f"{heures}h {minutes}min"
            else:
                temps_str = f"{temps}min"
            menu_table.add_row(plat.code, plat.nom, f"{plat.prix:.2f} FCFA", temps_str)
        
        console.print("\n")
        console.print(menu_table)

    def to_dict(self):
        """Convertit le Menu en dictionnaire pour la sérialisation JSON."""
        return {
            "plats": [plat.to_dict() for plat in self.plats.values()]
        }

    @staticmethod
    def from_dict(data):
        """Crée un objet Menu à partir d'un dictionnaire."""
        menu = Menu()
        for plat_data in data["plats"]:
            plat = Plat.from_dict(plat_data)
            menu.plats[plat.code] = plat # Ajouter en utilisant le code comme clé
        return menu
