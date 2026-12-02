# Projet de gestion médicale

Projet universitaire réalisé en binôme par **Kadidiatou DEMBELE** et **Mamadou Sada LY**.

## Présentation

Ce projet Python simule un système de gestion médicale reposant sur une base de données MySQL. Il utilise SQLAlchemy pour modéliser les données et interagir avec la base, Faker pour générer des données fictives, puis des bibliothèques d'analyse et de visualisation pour exploiter les informations.

Le programme couvre notamment :
- la gestion des patients, médecins et établissements ;
- les consultations, prescriptions, examens et factures ;
- les rendez-vous et les comptes utilisateurs (administrateur, secrétaire et médecin) ;
- l'extraction d'indicateurs et leur export au format CSV ;
- la production de graphiques ;
- des expérimentations de machine learning : regroupement de patients, identification de profils et prédiction de la charge des médecins.

> **Projet pédagogique :** les données sont générées avec Faker. Ce dépôt n'est pas un logiciel médical destiné à être utilisé en production et ne doit recevoir aucune donnée réelle de patient. Les mots de passe des comptes applicatifs sont stockés en clair dans cette version du modèle : n'utilisez jamais de vrais identifiants.

## Technologies

- Python
- MySQL et SQLAlchemy
- Faker
- pandas et Matplotlib
- scikit-learn

## Arborescence

```text
Gestion-medicale/
├── src/                 # Modèles SQLAlchemy et programme principal
├── graphiques/          # Visualisations produites par le projet
├── docs/                # Rapport du projet
├── .env.example         # Modèle de configuration
├── .gitignore
└── requirements.txt
```

## Installation

Prérequis : Python 3.10 ou supérieur et un serveur MySQL accessible.

1. Cloner le dépôt puis se placer dans son dossier.
2. Créer et activer un environnement virtuel.

```bash
python -m venv .venv
```

Sous Windows :

```powershell
.venv\Scripts\Activate.ps1
```

Sous macOS ou Linux :

```bash
source .venv/bin/activate
```

3. Installer les dépendances :

```bash
pip install -r requirements.txt
```

4. Copier `.env.example` vers `.env`, puis renseigner l'URL de connexion à votre propre base MySQL :

```text
DATABASE_URL=mysql+pymysql://UTILISATEUR:MOT_DE_PASSE@HOTE:PORT/NOM_BASE
```

La base indiquée dans cette URL doit déjà exister et l'utilisateur MySQL doit disposer des droits nécessaires pour créer des tables et y insérer des données.

## Exécution

Depuis la racine du dépôt :

```bash
python src/projet.py
```

Le programme crée les tables manquantes, génère des données fictives, exécute les extractions, écrit les résultats CSV dans `exports/` et produit les graphiques dans `graphiques/`. Le dossier `exports/` est ignoré par Git afin d'éviter de publier des données nominatives issues des exports.

**Important :** exécuter le programme sur une base de test dédiée. Chaque exécution peut ajouter de nouvelles données fictives à la base. Ne pas utiliser une base contenant des données importantes.

## Rapport

Le rapport présentant la conception de la base, son fonctionnement et les analyses réalisées est disponible dans [`docs/rapport-projet.pdf`](docs/rapport-projet.pdf).
