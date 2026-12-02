from sqlalchemy import BigInteger, Column, Date, Integer, String
from sqlalchemy.orm import relationship

from database import Base


class Patient(Base):
    __tablename__ = "patients"

    # donnees principales du patient
    id_p = Column(Integer, primary_key=True, autoincrement=True)
    nom_p = Column(String(50), nullable=False)
    prenom_p = Column(String(50), nullable=False)
    date_naissance = Column(Date, nullable=False)
    genre = Column(String(50), nullable=False)
    adresse = Column(String(50), nullable=False)
    num_secu = Column(BigInteger, nullable=False, unique=True)

    # tout ce qui depend du patient est supprime avec lui
    consultations = relationship(
        "Consultation",
        back_populates="patient",
        cascade="all, delete-orphan",
    )
    rendez_vous = relationship(
        "RendezVous",
        back_populates="patient",
        cascade="all, delete-orphan",
    )
    examens = relationship(
        "Examen",
        back_populates="patient",
        cascade="all, delete-orphan",
    )
    factures = relationship(
        "Facture",
        back_populates="patient",
        cascade="all, delete-orphan",
    )
