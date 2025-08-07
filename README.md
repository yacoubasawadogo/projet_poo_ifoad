# Auteurs
SAWADOGO Yacouba et TAPSOBA Kiswendsida Alice Nicole

# Simulateur de Gestion de Restaurant

Un simulateur de gestion de restaurant interactif développé en Python, utilisant le paradigme de la Programmation Orientée Objet (POO) pour modéliser le fonctionnement quotidien d'un établissement. Ce projet permet de gérer un menu, des employés, des tables et de suivre les finances du restaurant à travers une interface en ligne de commande (CLI) conviviale.

## ✨ Fonctionnalités

- **Simulation en temps réel** : Avancez le temps et observez l'activité du restaurant (arrivée de clients, prises de commandes, préparation des plats, paiements).
- **Gestion du menu** : Ajoutez, modifiez et supprimez des plats, chacun ayant un prix et un temps de préparation.
- **Gestion du personnel** : Recrutez des serveurs et des cuisiniers, ajustez leurs salaires et suivez leurs gains.
- **Persistance des données** : Sauvegardez et chargez l'état complet de votre restaurant dans un fichier JSON, vous permettant de reprendre la simulation à tout moment.
- **Interface utilisateur riche** : Profitez d'une interface en ligne de commande colorée et organisée grâce à la bibliothèque `rich`.
- **Rapports financiers** : Générez un rapport de fin de journée pour voir le chiffre d'affaires, les coûts salariaux et la durée totale de la simulation.

## 📁 Structure du Projet

Le projet est organisé en plusieurs fichiers pour une meilleure modularité et pour illustrer une bonne pratique de la POO en Python.

```
.
├── main.py              # Point d'entrée de l'application, gère le menu principal.
├── restaurant.py        # Contient la classe `Restaurant` et la logique de simulation et d'affichage.
├── menu.py              # Contient la classe `Menu`.
├── plat.py              # Contient la classe `Plat`.
├── employe.py           # Contient la classe abstraite `Employe`.
├── serveur.py           # Contient la classe `Serveur` (hérite de `Employe`).
├── cuisinier.py         # Contient la classe `Cuisinier` (hérite de `Employe`).
├── restaurant_table.py  # Contient la classe `RestaurantTable`.
├── client.py            # Contient la classe `Client`.
├── commande.py          # Contient la classe `Commande`.
└── README.md            # Ce fichier de documentation.
```

## 🚀 Installation

1. Assurez-vous d'avoir Python installé sur votre machine.

2. Installez la bibliothèque `rich` en utilisant pip :
   ```bash
   pip install rich
   ```

3. Placez tous les fichiers du projet (`.py`) dans le même répertoire.

## 🎮 Utilisation

Pour démarrer la simulation, exécutez simplement le fichier `main.py` depuis votre terminal :

```bash
python main.py
```

L'application tentera de charger l'état de la dernière session (depuis `restaurant_state.json`). Si aucun fichier de sauvegarde n'est trouvé, un nouveau restaurant sera initialisé.

### Menu principal

Le menu principal vous permettra de :

- **Avancer le temps** : Faites avancer la simulation de X minutes.
- **Afficher le statut** : Obtenez un aperçu de l'état actuel du restaurant.
- **Gérer le menu** : Ajoutez, modifiez ou supprimez des plats.
- **Gérer les employés** : Embauchez, modifiez ou licenciez du personnel.
- **À propos du restaurant** : Affichez les informations de base du restaurant.
- **Fin de journée** : Fermez le restaurant, générez un rapport et sauvegardez l'état.
- **Sauvegarder l'état** : Sauvegardez manuellement la progression sans fermer l'application.

## 💾 Persistance des Données

La sauvegarde et le chargement de l'état du restaurant sont gérés via le format JSON. Chaque classe d'entité est équipée de méthodes `to_dict()` et `from_dict()` pour sérialiser et désérialiser les objets. Le fichier `restaurant_state.json` est automatiquement créé ou mis à jour à chaque sauvegarde.
