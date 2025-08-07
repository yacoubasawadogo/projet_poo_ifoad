from employe import Employe
from commande import Commande
from plat import Plat
from rich.console import Console
from typing import Union

console = Console()

class Cuisinier(Employe):
    """Représente un cuisinier, spécialisation d'Employe."""
    def __init__(self, nom, salaire_horaire):
        super().__init__(nom, salaire_horaire)
        self.poste = "Cuisinier"
        self.commandes_en_preparation = {} # Dictionnaire {id_commande: temps_restant}

    def travailler(self, temps_simule) -> Union[int, None]:
        """Simule le travail du cuisinier en réduisant le temps de préparation."""
        commandes_terminees = []
        # Itérer sur une copie pour permettre la modification du dictionnaire pendant l'itération
        for commande_id, temps_restant in list(self.commandes_en_preparation.items()):
            temps_restant -= temps_simule
            if temps_restant <= 0:
                commandes_terminees.append(commande_id)
            else:
                self.commandes_en_preparation[commande_id] = temps_restant
        
        # Traiter toutes les commandes terminées
        if commandes_terminees:
            for commande_id in commandes_terminees:
                console.print(f"[bold magenta]Le cuisinier {self.nom} a terminé la commande {commande_id}.[/bold magenta]")
                del self.commandes_en_preparation[commande_id]
                # Retourner l'ID de la première commande terminée (ou gérer une liste si nécessaire)
                return commande_id # Retourne l'ID de la première commande terminée pour signalement
        
        return None # Retourne None si aucune commande n'est terminée

    def recevoir_commande(self, commande: Commande):
        """Le cuisinier reçoit une nouvelle commande à préparer."""
        console.print(f"[bold blue]Le cuisinier {self.nom} reçoit la commande pour la table {commande.table.numero}.[/bold blue]")
        commande.statut = "en préparation"
        temps_preparation_total = sum(plat.temps_preparation for plat in commande.plats)
        self.commandes_en_preparation[commande.id] = temps_preparation_total
        console.print(f"[italic]Temps de préparation estimé: {temps_preparation_total} minutes.[/italic]")

    def to_dict(self):
        """Convertit l'objet Cuisinier en dictionnaire pour la sérialisation JSON."""
        data = super().to_dict()
        # Les commandes en préparation ne sont pas persistées car trop complexes à re-lier
        return data
