from abc import ABC, abstractmethod
from typing import Any, Union

class Employe(ABC):
    """Classe abstraite de base pour tous les employés."""
    _next_code = 1
    
    def __init__(self, nom, salaire_horaire):
        self.nom = nom
        self.code = f"EMP{Employe._next_code}"
        Employe._next_code += 1
        self.salaire_horaire = salaire_horaire

    @abstractmethod
    def travailler(self, temps_simule) -> Union[Any, None]:
        """Méthode abstraite que chaque employé doit implémenter."""
        pass

    def to_dict(self):
        """Convertit l'objet Employe en dictionnaire pour la sérialisation JSON."""
        return {
            "code": self.code,
            "nom": self.nom,
            "salaire_horaire": self.salaire_horaire,
            "poste": self.poste # Ajout du poste pour la désérialisation
        }

    @staticmethod
    def from_dict(data):
        """Crée un objet Employe (ou sous-classe) à partir d'un dictionnaire."""
        # Importations locales pour éviter les dépendances circulaires au niveau du module
        # Ces imports doivent être faits ici car Employe.from_dict est un point d'entrée
        # pour la création de Serveur et Cuisinier lors du chargement.
        from serveur import Serveur
        from cuisinier import Cuisinier

        # Ajuster _next_code pour qu'il soit supérieur au code chargé
        current_code_num = int(data["code"][3:])
        if current_code_num >= Employe._next_code:
            Employe._next_code = current_code_num + 1

        if data["poste"] == "Serveur":
            employe = Serveur(data["nom"], data["salaire_horaire"])
        elif data["poste"] == "Cuisinier":
            employe = Cuisinier(data["nom"], data["salaire_horaire"])
        else:
            raise ValueError(f"Poste inconnu: {data['poste']}")
        
        employe.code = data["code"] # S'assurer que le code est correctement défini lors du chargement
        return employe
