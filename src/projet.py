import csv
import os
import random
from datetime import date

from faker import Faker
from sqlalchemy import func, select

try:
    import pandas as pd
    import matplotlib.pyplot as plt
except ImportError:
    pd = None
    plt = None

try:
    from sklearn.cluster import KMeans
    from sklearn.linear_model import LinearRegression
    from sklearn.tree import DecisionTreeClassifier
except ImportError:
    KMeans = None
    LinearRegression = None
    DecisionTreeClassifier = None

from Admin import Admin
from Consultation import Consultation
from Etablissement import Etablissement
from Examen import Examen
from Facture import Facture
from Medecin import Medecin
from MedecinUser import MedecinUser
from Patient import Patient
from Prescription import Prescription
from RendezVous import RendezVous
from Rattacher import Rattacher
from Secretaire import Secretaire
from Utilisateur import Utilisateur
from database import Base, engine, session


# generation et insertion des donnees avec faker
def generer_donnees():
    fake = Faker("fr_FR")

    # on cree les comptes capables de gerer les rendez-vous
    utilisateurs_staff = []
    utilisateurs_staff.append(Admin(login="admin1", mot_de_passe="passAdmin"))

    for i in range(3):
        utilisateurs_staff.append(
            Secretaire(login=f"secretaire{i + 1}", mot_de_passe=f"passSec{i + 1}")
        )

    session.add_all(utilisateurs_staff)
    session.commit()

    # on cree quelques lieux de consultation
    etablissements = []
    for _ in range(3):
        et = Etablissement(
            nom_et=f"Centre {fake.last_name()}"[:50],
            type_et=random.choice(["Clinique", "Antenne"])[:50],
            adresse_et=fake.street_name()[:50],
            telephone_et=fake.phone_number()[:50],
        )
        etablissements.append(et)

    session.add_all(etablissements)
    session.commit()

    # chaque medecin recoit aussi un compte utilisateur pour se connecter
    medecins = []
    for i in range(20):
        m = Medecin(
            nom_m=fake.last_name()[:50],
            prenom_m=fake.first_name()[:50],
            specialite_m=random.choice(["Généraraliste", "Cardiologue", "Pédiatre"])[:50],
            email=fake.unique.email()[:50],
        )
        m.etablissements.extend(random.sample(etablissements, k=random.randint(1, 2)))
        medecins.append(m)
        session.add(m)
        # on sauvegarde ici pour recuperer l'id du medecin avant de creer son compte
        session.commit()

        m_user = MedecinUser(
            login=f"dr.{m.nom_m.lower()}_{i}"[:50],
            mot_de_passe="pwdMedecin"[:50],
            id_m=m.id_m,
        )
        session.add(m_user)

    session.commit()

    # on genere une base de patients assez grande pour tester les requetes
    patients = []
    for _ in range(200):
        p = Patient(
            nom_p=fake.last_name()[:50],
            prenom_p=fake.first_name()[:50],
            date_naissance=fake.date_of_birth(minimum_age=1, maximum_age=90),
            genre=random.choice(["M", "F"])[:50],
            adresse=fake.street_name()[:50],
            num_secu=fake.unique.random_number(digits=13, fix_len=True),
        )
        patients.append(p)

    session.add_all(patients)
    session.commit()

    # les consultations relient un patient a un medecin sur une date donnee
    for _ in range(300):
        c = Consultation(
            date_c=fake.date_between(start_date="-3y", end_date="now"),
            motif_c=random.choice(["fièvvre", "douleur", "contrôle", "bilan"])[:50],
            patient=random.choice(patients),
            medecin=random.choice(medecins),
        )
        session.add(c)
        session.commit()

        # une consultation sur deux environ recoit une prescription
        if random.random() > 0.5:
            pr = Prescription(
                date_p=c.date_c,
                description=fake.sentence(nb_words=4)[:50],
                consultation=c,
            )
            session.add(pr)

    # chaque patient recoit une ou deux factures et parfois un examen
    for p in patients:
        for _ in range(random.randint(1, 2)):
            f = Facture(
                montant=round(random.uniform(25.0, 150.0), 2),
                date_f=fake.date_between(start_date="-1y", end_date="now"),
                statut_f=random.choice(["Payée", "En attente"])[:50],
                patient=p,
            )
            session.add(f)

        if random.random() < 0.3:
            ex = Examen(
                type_ex=random.choice(["Sanguin", "Urinaire", "Radio"])[:50],
                resultat=random.choice(["Normal", "Légère hausse", "Stable"])[:50],
                date_ex=fake.date_between(start_date="-1y", end_date="now"),
                patient=p,
            )
            session.add(ex)

    session.commit()

    # les rendez-vous melangent les patients, les medecins et les etablissements
    rendez_vous = []
    tous_utilisateurs = utilisateurs_staff + session.scalars(select(MedecinUser)).all()

    for _ in range(250):
        med = random.choice(medecins)
        etab = (
            random.choice(med.etablissements)
            if med.etablissements
            else random.choice(etablissements)
        )

        rdv = RendezVous(
            statut_r=random.choice(["Planifiée", "Honorée", "Annulée"])[:50],
            date_heure=fake.date_time_between(start_date="-6m", end_date="+6m"),
            utilisateur=random.choice(tous_utilisateurs),
            medecin=med,
            patient=random.choice(patients),
            etablissement=etab,
        )
        rendez_vous.append(rdv)

    session.add_all(rendez_vous)
    session.commit()

    print("\n Base de données initialisées!")


# fonctions d'extraction des donnees
def consultations_par_medecin_et_annee():
    # on regroupe les consultations par medecin et par annee
    annee = func.year(Consultation.date_c).label("annee")
    nombre_consultations = func.count(Consultation.id_c).label("nombre_consultations")

    requete = (
        select(
            Medecin.id_m,
            Medecin.nom_m,
            Medecin.prenom_m,
            annee,
            nombre_consultations,
        )
        .join(Consultation, Consultation.id_m == Medecin.id_m)
        .group_by(Medecin.id_m, Medecin.nom_m, Medecin.prenom_m, annee)
        .order_by(annee, Medecin.nom_m, Medecin.prenom_m)
    )

    return session.execute(requete).all()


def rendez_vous_par_etablissement_et_annee():
    # on compte les rendez-vous par etablissement et par annee
    annee = func.year(RendezVous.date_heure).label("annee")
    nombre_rendez_vous = func.count(RendezVous.id_r).label("nombre_rendez_vous")

    requete = (
        select(
            Etablissement.id_et,
            Etablissement.nom_et,
            annee,
            nombre_rendez_vous,
        )
        .join(RendezVous, RendezVous.id_et == Etablissement.id_et)
        .group_by(Etablissement.id_et, Etablissement.nom_et, annee)
        .order_by(annee, nombre_rendez_vous.desc(), Etablissement.nom_et)
    )

    return session.execute(requete).all()


def consultations_par_patient_sur_5_ans():
    # on garde seulement les consultations des cinq dernieres annees
    annee_min = date.today().year - 4
    nombre_consultations = func.count(Consultation.id_c).label("nombre_consultations")

    requete = (
        select(
            Patient.id_p,
            Patient.nom_p,
            Patient.prenom_p,
            nombre_consultations,
        )
        .join(Consultation, Consultation.id_p == Patient.id_p)
        .where(func.year(Consultation.date_c) >= annee_min)
        .group_by(Patient.id_p, Patient.nom_p, Patient.prenom_p)
        .order_by(nombre_consultations.desc(), Patient.nom_p, Patient.prenom_p)
    )

    return session.execute(requete).all()


def factures_en_attente():
    # on recupere les factures non payees pour faciliter le suivi administratif
    requete = (
        select(
            Facture.id_f,
            Patient.nom_p,
            Patient.prenom_p,
            Facture.montant,
            Facture.date_f,
            Facture.statut_f,
        )
        .join(Patient, Patient.id_p == Facture.id_p)
        .where(Facture.statut_f == "En attente")
        .order_by(Facture.date_f, Patient.nom_p, Patient.prenom_p)
    )

    return session.execute(requete).all()


def prochains_rendez_vous():
    # on liste les rendez-vous a venir avec les noms utiles a l'affichage
    requete = (
        select(
            RendezVous.id_r,
            RendezVous.date_heure,
            RendezVous.statut_r,
            Patient.nom_p,
            Patient.prenom_p,
            Medecin.nom_m,
            Medecin.prenom_m,
            Etablissement.nom_et,
        )
        .join(Patient, Patient.id_p == RendezVous.id_p)
        .join(Medecin, Medecin.id_m == RendezVous.id_m)
        .join(Etablissement, Etablissement.id_et == RendezVous.id_et)
        .where(RendezVous.date_heure >= date.today())
        .order_by(RendezVous.date_heure)
    )

    return session.execute(requete).all()


def exporter_csv(nom_fichier, entetes, lignes):
    # tous les exports sont ranges dans le meme dossier
    os.makedirs("exports", exist_ok=True)
    chemin = os.path.join("exports", nom_fichier)

    # utf-8-sig aide excel a lire correctement les fichiers csv
    with open(chemin, "w", newline="", encoding="utf-8-sig") as fichier:
        writer = csv.writer(fichier, delimiter=";")
        writer.writerow(entetes)
        writer.writerows(lignes)

    print(f"Export CSV cree : {chemin}")


def exporter_donnees_csv():
    # chaque extraction est envoyee dans son propre fichier csv
    exporter_csv(
        "consultations_par_medecin_et_annee.csv",
        ["id_m", "nom_m", "prenom_m", "annee", "nombre_consultations"],
        consultations_par_medecin_et_annee(),
    )

    exporter_csv(
        "rendez_vous_par_etablissement_et_annee.csv",
        ["id_et", "nom_et", "annee", "nombre_rendez_vous"],
        rendez_vous_par_etablissement_et_annee(),
    )

    exporter_csv(
        "consultations_par_patient_sur_5_ans.csv",
        ["id_p", "nom_p", "prenom_p", "nombre_consultations"],
        consultations_par_patient_sur_5_ans(),
    )

    exporter_csv(
        "factures_en_attente.csv",
        ["id_f", "nom_p", "prenom_p", "montant", "date_f", "statut_f"],
        factures_en_attente(),
    )

    exporter_csv(
        "prochains_rendez_vous.csv",
        [
            "id_r",
            "date_heure",
            "statut_r",
            "nom_patient",
            "prenom_patient",
            "nom_medecin",
            "prenom_medecin",
            "nom_etablissement",
        ],
        prochains_rendez_vous(),
    )


def afficher_extractions():
    # affichage rapide dans la console pour verifier les resultats
    print("\n nombre de consultations par medecin et par annee ")
    for ligne in consultations_par_medecin_et_annee():
        print(
            f"{ligne.annee} | Dr {ligne.nom_m} {ligne.prenom_m} : "
            f"{ligne.nombre_consultations} consultation"
        )

    print("\n nombre de rendez-vous par etablissement et par annee ")
    for ligne in rendez_vous_par_etablissement_et_annee():
        print(
            f"{ligne.annee} | {ligne.nom_et} : "
            f"{ligne.nombre_rendez_vous} rendez-vous"
        )

    print("\n nombre de consultations par patient sur les 5 dernieres annees ")
    for ligne in consultations_par_patient_sur_5_ans():
        print(
            f"{ligne.nom_p} {ligne.prenom_p} : "
            f"{ligne.nombre_consultations} consultation"
        )


def bibliotheques_visualisation_disponibles():
    # on garde le projet executable meme si pandas ou matplotlib ne sont pas installes
    if pd is not None and plt is not None:
        return True

    return False


def lire_export(nom_fichier):
    # les fichiers csv du projet utilisent le point-virgule comme separateur
    chemin = os.path.join("exports", nom_fichier)
    return pd.read_csv(chemin, sep=";")


def enregistrer_graphique(nom_fichier):
    # les graphiques sont gardes pour pouvoir les mettre dans un rapport
    os.makedirs("graphiques", exist_ok=True)
    chemin = os.path.join("graphiques", nom_fichier)
    plt.tight_layout()
    plt.savefig(chemin, dpi=150)
    plt.show()
    plt.close()


def visualiser_surcharge_medecins():
    # on additionne les consultations de chaque medecin sur toutes les annees
    df = lire_export("consultations_par_medecin_et_annee.csv")
    medecins = (
        df.groupby(["id_m", "nom_m", "prenom_m"], as_index=False)[
            "nombre_consultations"
        ]
        .sum()
        .sort_values("nombre_consultations", ascending=False)
    )
    medecins["medecin"] = "Dr " + medecins["nom_m"] + " " + medecins["prenom_m"]

    plt.figure(figsize=(12, 6))
    plt.barh(
        medecins["medecin"],
        medecins["nombre_consultations"],
        color="steelblue",
    )
    plt.title("surcharge des medecins sur toutes les annees")
    plt.xlabel("nombre total de consultations")
    plt.ylabel("medecin")
    plt.grid(axis="x", alpha=0.3)
    plt.gca().invert_yaxis()
    enregistrer_graphique("surcharge_medecins.png")

    plt.figure(figsize=(9, 5))
    plt.hist(
        medecins["nombre_consultations"],
        bins=min(8, len(medecins)),
        color="darkorange",
        edgecolor="black",
    )
    plt.title("repartition de la charge entre les medecins")
    plt.xlabel("nombre de consultations")
    plt.ylabel("nombre de medecins")
    plt.grid(axis="y", alpha=0.3)
    enregistrer_graphique("histogramme_charge_medecins.png")



def visualiser_etablissements_frequentes():
    # on repere les etablissements qui concentrent le plus de rendez-vous
    df = lire_export("rendez_vous_par_etablissement_et_annee.csv")
    etablissements = (
        df.groupby(["id_et", "nom_et"], as_index=False)["nombre_rendez_vous"]
        .sum()
        .sort_values("nombre_rendez_vous", ascending=False)
    )

    plt.figure(figsize=(10, 5))
    plt.bar(
        etablissements["nom_et"],
        etablissements["nombre_rendez_vous"],
        color="seagreen",
    )
    plt.title("etablissements les plus frequentes")
    plt.xlabel("etablissement")
    plt.ylabel("nombre total de rendez-vous")
    plt.grid(axis="y", alpha=0.3)
    plt.xticks(rotation=25, ha="right")
    enregistrer_graphique("etablissements_frequentes.png")



def visualiser_activite_patients():
    # on regarde quels patients ont eu le plus de consultations sur cinq ans
    df = lire_export("consultations_par_patient_sur_5_ans.csv")
    patients = df.sort_values("nombre_consultations", ascending=False).copy()
    patients["patient"] = patients["nom_p"] + " " + patients["prenom_p"]
    patients_principaux = patients.head(15)

    plt.figure(figsize=(12, 6))
    plt.barh(
        patients_principaux["patient"],
        patients_principaux["nombre_consultations"],
        color="mediumpurple",
    )
    plt.title("patients les plus actifs sur les cinq dernieres annees")
    plt.xlabel("nombre de consultations")
    plt.ylabel("patient")
    plt.grid(axis="x", alpha=0.3)
    plt.gca().invert_yaxis()
    enregistrer_graphique("activite_patients_5_ans.png")

    plt.figure(figsize=(9, 5))
    plt.hist(
        patients["nombre_consultations"],
        bins=range(1, int(patients["nombre_consultations"].max()) + 2),
        color="indianred",
        edgecolor="black",
    )
    plt.title("repartition de l'activite medicale des patients")
    plt.xlabel("nombre de consultations sur cinq ans")
    plt.ylabel("nombre de patients")
    plt.grid(axis="y", alpha=0.3)
    enregistrer_graphique("histogramme_activite_patients.png")



def exploiter_donnees_extraites():
    # cette partie transforme les csv en graphiques
    if not bibliotheques_visualisation_disponibles():
        return


    visualiser_surcharge_medecins()
    visualiser_etablissements_frequentes()
    visualiser_activite_patients()


def bibliotheques_machine_learning_disponibles():
    # on verifie que pandas et scikit-learn sont disponibles avant de lancer les modeles
    if (
        pd is not None
        and KMeans is not None
        and LinearRegression is not None
        and DecisionTreeClassifier is not None
    ):
        return True

    print("\n machine learning impossible pour le moment")
    print("il faut installe scikit-learn avec ") 
    return False


def predire_charge_medecins():
    # la regression lineaire estime la charge moyenne des medecins pour l'annee suivante
    df = lire_export("consultations_par_medecin_et_annee.csv")
    charge_annuelle = (
        df.groupby("annee", as_index=False)["nombre_consultations"]
        .mean()
        .sort_values("annee")
    )

    if len(charge_annuelle) < 2:
        print("\n regression lineaire impossible")
        print("il faut au moins deux annees ")
        return

    x = charge_annuelle[["annee"]]
    y = charge_annuelle["nombre_consultations"]

    modele = LinearRegression()
    modele.fit(x, y)

    annee_suivante = int(charge_annuelle["annee"].max()) + 1
    prediction = modele.predict(pd.DataFrame({"annee": [annee_suivante]}))[0]

    os.makedirs("exports", exist_ok=True)
    pd.DataFrame(
        {
            "annee": [annee_suivante],
            "charge_moyenne_predite": [round(prediction, 1)],
        }
    ).to_csv(
        os.path.join("exports", "prediction_charge_medecins.csv"),
        sep=";",
        index=False,
        encoding="utf-8-sig",
    )

    print("prediction sauvegardee dans exports/prediction_charge_medecins.csv")


def regrouper_patients():
    # kmeans regroupe les patients selon leur niveau d'activite medicale
    df = lire_export("consultations_par_patient_sur_5_ans.csv")
    patients = df.copy()
    patients["patient"] = patients["nom_p"] + " " + patients["prenom_p"]

    nombre_groupes = min(3, len(patients))
    if nombre_groupes < 2:
        print("\n clustering impossible")
        print("il faut au moins deux patients pour former des groupes")
        return

    modele = KMeans(n_clusters=nombre_groupes, random_state=42, n_init=10)
    patients["cluster"] = modele.fit_predict(patients[["nombre_consultations"]])


    os.makedirs("exports", exist_ok=True)
    patients.to_csv(
        os.path.join("exports", "patients_clusters.csv"),
        sep=";",
        index=False,
        encoding="utf-8-sig",
    )

    print("les groupes sont sauvegardes dans exports/patients_clusters.csv")


def classer_patient(nombre_consultations):
    # les seuils suivent les profils demandes dans le sujet
    if nombre_consultations < 3:
        return "faible risque"
    if nombre_consultations < 7:
        return "risque moyen"
    return "fort risque"


def identifier_profils_patients():
    # l'arbre de decision apprend les profils a partir du nombre de consultations
    df = lire_export("consultations_par_patient_sur_5_ans.csv")
    patients = df.copy()
    patients["patient"] = patients["nom_p"] + " " + patients["prenom_p"]
    patients["profil_patient"] = patients["nombre_consultations"].apply(classer_patient)

    x = patients[["nombre_consultations"]]
    y = patients["profil_patient"]

    modele = DecisionTreeClassifier(random_state=42)
    modele.fit(x, y)

    os.makedirs("exports", exist_ok=True)
    patients.to_csv(
        os.path.join("exports", "profils_patients.csv"),
        sep=";",
        index=False,
        encoding="utf-8-sig",
    )

    print("les profils sont sauvegardes dans exports/profils_patients.csv")


def appliquer_machine_learning():
    # cette partie cree les fichiers issus des modeles scikit-learn
    if not bibliotheques_machine_learning_disponibles():
        return

    print("\n--- machine learning avec scikit-learn ---")
    predire_charge_medecins()
    regrouper_patients()
    identifier_profils_patients()


# execution principale

if __name__ == "__main__":
    # Cree les tables manquantes sans supprimer les donnees deja presentes.
    # Utiliser une base de test dediee pour les executions du projet.
    Base.metadata.create_all(engine)

    # on remplit la base avec des donnees de

    print("Alimentation de la base de données")
    generer_donnees()

    # on lance les requetes demandees dans le projet

    print("Extraction des donnees")
    afficher_extractions()

    # on sauvegarde les resultats pour pouvoir les rendre ou les ouvrir dans excel

    print("Export des donnees en CSV")
    exporter_donnees_csv()

    # on cree les graphiques
    print("Exploitation des donnees extraites")
    exploiter_donnees_extraites()

    # on lance les modeles de machine learning sur les csv
    
    appliquer_machine_learning()

    # fermeture de la session

    session.close()