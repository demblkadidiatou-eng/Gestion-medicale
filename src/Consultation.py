from sqlalchemy import Column, Date, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from database import Base


class Consultation(Base):
    __tablename__ = "consultations"

    # une consultation garde la date et le motif du passage du patient
    id_c = Column(Integer, primary_key=True, autoincrement=True)
    date_c = Column(Date, nullable=False)
    motif_c = Column(String(50), nullable=False)

    # chaque consultation appartient a un patient et a un medecin
    id_p = Column(
        Integer,
        ForeignKey("patients.id_p", ondelete="CASCADE"),
        nullable=False,
    )
    id_m = Column(
        Integer,
        ForeignKey("medecins.id_m", ondelete="CASCADE"),
        nullable=False,
    )

    patient = relationship("Patient", back_populates="consultations")
    medecin = relationship("Medecin", back_populates="consultations")
    # une consultation peut donner lieu a plusieurs prescriptions
    prescriptions = relationship(
        "Prescription",
        back_populates="consultation",
        cascade="all, delete-orphan",
    )
