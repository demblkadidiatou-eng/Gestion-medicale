from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from database import Base


class Etablissement(Base):
    __tablename__ = "etablissements"

    # lieu ou les medecins peuvent recevoir les patients
    id_et = Column(Integer, primary_key=True, autoincrement=True)
    nom_et = Column(String(50), nullable=False)
    type_et = Column(String(50), nullable=False)
    adresse_et = Column(String(50), nullable=False)
    telephone_et = Column(String(50), nullable=False)

    # relation plusieurs a plusieurs avec les medecins via la table rattacher
    medecins = relationship(
        "Medecin",
        secondary="rattacher",
        back_populates="etablissements",
    )
    # rendez-vous planifies dans cet etablissement
    rendez_vous = relationship(
        "RendezVous",
        back_populates="etablissement",
        cascade="all, delete-orphan",
    )
