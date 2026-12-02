from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from database import Base


class Medecin(Base):
    __tablename__ = "medecins"

    # informations du medecin dans le monde reel
    id_m = Column(Integer, primary_key=True, autoincrement=True)
    nom_m = Column(String(50), nullable=False)
    prenom_m = Column(String(50), nullable=False)
    specialite_m = Column(String(50), nullable=False)
    email = Column(String(50), nullable=False, unique=True)

    # un medecin peut travailler dans plusieurs etablissements
    etablissements = relationship(
        "Etablissement",
        secondary="rattacher",
        back_populates="medecins",
    )
    # historique medical lie aux consultations du medecin
    consultations = relationship(
        "Consultation",
        back_populates="medecin",
        cascade="all, delete-orphan",
    )
    # rendez-vous pris avec ce medecin
    rendez_vous = relationship(
        "RendezVous",
        back_populates="medecin",
        cascade="all, delete-orphan",
    )
    # compte applicatif permettant au medecin de se connecter
    compte_utilisateur = relationship(
        "MedecinUser",
        back_populates="medecin_physique",
        uselist=False,
        cascade="all, delete-orphan",
    )
