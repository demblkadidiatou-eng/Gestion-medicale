# Système de gestion médicale — Python, MySQL & Data Science

## Présentation

Ce projet académique, réalisé en binôme, consiste à concevoir et exploiter une base de données relationnelle simulant le fonctionnement d'un système de gestion médicale.

Au-delà de la modélisation de la base de données, le projet met en œuvre une chaîne complète de traitement : génération de données fictives, insertion dans MySQL, extraction d'indicateurs, analyse statistique, visualisation et expérimentation de modèles de machine learning.

L'objectif est de transformer les données stockées en informations permettant d'observer l'activité des patients, des médecins et des établissements de santé.

## Technologies utilisées

- **Python** — développement et orchestration des traitements
- **MySQL** — stockage des données
- **SQLAlchemy** — modélisation relationnelle et requêtes
- **Faker** — génération de données fictives
- **Pandas** — manipulation et analyse des données
- **Matplotlib** — visualisation
- **Scikit-learn** — modèles de machine learning
- **PyMySQL** — connexion à MySQL

## Architecture du projet

```text
gestion-medicale-python/
│
├── src/
│   ├── projet.py
│   ├── database.py
│   ├── Utilisateur.py
│   ├── Admin.py
│   ├── Secretaire.py
│   ├── MedecinUser.py
│   ├── Patient.py
│   ├── Medecin.py
│   ├── Etablissement.py
│   ├── Rattacher.py
│   ├── RendezVous.py
│   ├── Consultation.py
│   ├── Prescription.py
│   ├── Examen.py
│   └── Facture.py
│
├── graphiques/
├── docs/
│   └── rapport-projet.pdf
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

Le fichier `projet.py` orchestre les différentes étapes : génération des données, extractions, exports CSV, visualisations et traitements de machine learning.

## Travail réalisé

### 1. Conception et modélisation de la base de données

La base de données repose sur plusieurs entités qui représentent les principales composantes d'un système médical :

- Patients et médecins
- Établissements et rattachement des médecins
- Rendez-vous et consultations
- Prescriptions et examens
- Factures
- Comptes utilisateurs

La modélisation a notamment nécessité de traiter deux aspects :

- **Héritage polymorphique :** centralisation des informations communes aux comptes dans une entité `Utilisateur`, avec trois spécialisations : administrateur, secrétaire et compte médecin.
- **Relations entre entités :** gestion des clés étrangères, des associations entre médecins et établissements et des dépendances entre les différentes données médicales.

SQLAlchemy permet de représenter cette structure relationnelle à travers des classes Python.

### 2. Génération et exploitation des données

Les données de test sont générées avec Faker, puis enregistrées dans la base MySQL.

Des requêtes SQLAlchemy permettent notamment de produire des indicateurs sur :

- Le nombre de consultations par médecin et par année.
- La fréquentation des établissements.
- L'activité des patients sur les cinq dernières années.
- Les factures en attente de paiement.
- Les prochains rendez-vous.

Les résultats sont exportés au format CSV afin de faciliter leur exploitation.

### 3. Analyse et visualisation

Les données extraites sont exploitées avec Pandas et Matplotlib pour produire cinq visualisations :

| Visualisation | Objectif |
|---|---|
| `surcharge_medecins.png` | Comparer le volume de consultations des médecins |
| `histogramme_charge_medecins.png` | Observer la répartition de leur activité |
| `etablissements_frequentes.png` | Comparer la fréquentation des établissements |
| `activite_patients_5_ans.png` | Identifier les patients les plus actifs |
| `histogramme_activite_patients.png` | Observer la distribution des consultations par patient |

### 4. Expérimentations de machine learning

Trois approches de scikit-learn sont utilisées :

| Méthode | Application dans le projet |
|---|---|
| Régression linéaire | Estimation de la charge moyenne future des médecins à partir des moyennes annuelles observées |
| K-Means | Regroupement des patients selon leur nombre de consultations |
| Arbre de décision | Attribution d'un profil de fréquentation à partir du nombre de consultations et de seuils définis dans le projet |

Ces expérimentations permettent d'explorer différentes approches d'analyse des données. Elles ne constituent pas des outils de diagnostic médical.

## Installation et exécution

### Prérequis

- Python 3.10 ou supérieur
- Un serveur MySQL accessible
- Une base de données MySQL dédiée au projet

### 1. Récupérer le projet

```bash
git clone URL_DU_DEPOT
cd gestion-medicale-python
```

### 2. Installer les dépendances

```bash
python -m pip install -r requirements.txt
```

Sous Linux ou macOS, remplacer éventuellement `python` par `python3`.

### 3. Configurer MySQL

Créer une base de données dédiée au projet sur votre serveur MySQL.

Copier le fichier `.env.example` sous le nom `.env`, puis renseigner les paramètres de connexion :

```text
DATABASE_URL=mysql+pymysql://UTILISATEUR:MOT_DE_PASSE@HOTE:PORT/NOM_BASE
```

Le fichier `.env` contient vos paramètres personnels de connexion. Il ne doit pas être publié sur GitHub.

### 4. Lancer le programme

Depuis la racine du dépôt :

```bash
python src/projet.py
```

Le programme crée les tables manquantes, génère les données fictives, effectue les extractions et produit les fichiers CSV et les graphiques.

**Attention :** chaque exécution ajoute de nouvelles données fictives à la base. Il est donc nécessaire d'utiliser une base dédiée aux tests et de ne pas y stocker de données importantes.

Les fichiers CSV sont générés dans le dossier `exports/`, créé automatiquement lors de l'exécution.

## Documentation

Le rapport du projet présente notamment la modélisation conceptuelle et logique de la base de données, les choix de conception, le fonctionnement du programme et l'interprétation des graphiques.

[Consulter le rapport du projet](docs/rapport-projet.pdf)

## Limites et précautions

- Les données utilisées sont fictives et générées avec Faker.
- Les modèles de machine learning sont des expérimentations réalisées sur les données simulées ; leurs résultats ne sont pas destinés à un usage médical réel.
- Les mots de passe des comptes applicatifs sont stockés en clair dans le modèle actuel. Ce projet ne doit pas être utilisé en production ni avec de véritables données de patients.

## Auteurs

**Kadidiatou DEMBELE** et **Mamadou Sada LY**

Projet académique réalisé en binôme.
