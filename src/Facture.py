from sqlalchemy import Column, Date, Float, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from database import Base


class Facture(Base):
    __tablename__ = "factures"

    # facture associee aux soins d'un patient
    id_f = Column(Integer, primary_key=True, autoincrement=True)
    montant = Column(Float, nullable=False)
    date_f = Column(Date, nullable=False)
    statut_f = Column(String(50), nullable=False)

    # chaque facture appartient a un seul patient
    id_p = Column(
        Integer,
        ForeignKey("patients.id_p", ondelete="CASCADE"),
        nullable=False,
    )
    patient = relationship("Patient", back_populates="factures")
