from sqlalchemy import Column, DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from database import Base


class RendezVous(Base):
    __tablename__ = "rendezvous"

    # un rendez-vous relie un patient, un medecin, un lieu et un utilisateur
    id_r = Column(Integer, primary_key=True, autoincrement=True)
    statut_r = Column(String(50), nullable=False)
    date_heure = Column(DateTime, nullable=False)

    # cles etrangeres vers toutes les tables utiles au rendez-vous
    id_u = Column(
        Integer,
        ForeignKey("utilisateurs.id_u", ondelete="CASCADE"),
        nullable=False,
    )
    id_m = Column(
        Integer,
        ForeignKey("medecins.id_m", ondelete="CASCADE"),
        nullable=False,
    )
    id_p = Column(
        Integer,
        ForeignKey("patients.id_p", ondelete="CASCADE"),
        nullable=False,
    )
    id_et = Column(
        Integer,
        ForeignKey("etablissements.id_et", ondelete="CASCADE"),
        nullable=False,
    )

    # relations pour naviguer facilement entre les objets python
    utilisateur = relationship("Utilisateur", back_populates="rendez_vous")
    medecin = relationship("Medecin", back_populates="rendez_vous")
    patient = relationship("Patient", back_populates="rendez_vous")
    etablissement = relationship("Etablissement", back_populates="rendez_vous")
