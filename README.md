# Gestion médicale – Python & MySQL

## Présentation

Projet académique réalisé en binôme dans le cadre de notre formation, portant sur la conception et l'exploitation d'une base de données dédiée à la gestion d'un système médical.

L'application est développée en Python et utilise MySQL pour le stockage des données, avec SQLAlchemy pour la gestion des interactions avec la base de données.

## Fonctionnalités

- Gestion des patients, médecins et établissements de santé.
- Gestion des rendez-vous et des consultations.
- Gestion des prescriptions, examens et factures.
- Gestion des utilisateurs et de leurs rôles.
- Génération de données fictives pour alimenter la base de données.
- Extraction et analyse des données.
- Création de graphiques pour visualiser l'activité médicale.
- Application de méthodes de machine learning pour le regroupement et la classification des patients ainsi que la prédiction de la charge des médecins.

## Technologies utilisées

- **Langage :** Python
- **Base de données :** MySQL
- **ORM :** SQLAlchemy
- **Génération de données :** Faker
- **Analyse et visualisation :** Pandas, Matplotlib
- **Machine learning :** Scikit-learn

## Structure du projet

```text
Gestion-medicale/
│
├── src/                  # Code source Python
├── graphiques/           # Graphiques générés
├── docs/                 # Rapport du projet
├── .env.example          # Exemple de configuration
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation

1. Cloner le dépôt :

```bash
git clone <URL_DU_DEPOT>
cd gestion-medicale-python
```

2. Créer un environnement virtuel :

```bash
python -m venv .venv
```

3. Activer l'environnement virtuel sous Windows :

```bash
.venv\Scripts\activate
```

4. Installer les dépendances :

```bash
pip install -r requirements.txt
```

5. Configurer la connexion MySQL en créant un fichier `.env` à partir de `.env.example`, puis renseigner la variable `DATABASE_URL`.

6. Lancer le programme :

```bash
python src/projet.py
```

## Rapport

Le rapport académique présentant le travail réalisé est disponible dans le dossier [`docs`](docs/).