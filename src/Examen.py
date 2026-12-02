from sqlalchemy import Column, Date, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from database import Base


class Examen(Base):
    __tablename__ = "examens"

    # resultat d'un examen medical passe par un patient
    id_ex = Column(Integer, primary_key=True, autoincrement=True)
    type_ex = Column(String(50), nullable=False)
    resultat = Column(String(50))
    date_ex = Column(Date, nullable=False)

    # chaque examen appartient a un seul patient
    id_p = Column(
        Integer,
        ForeignKey("patients.id_p", ondelete="CASCADE"),
        nullable=False,
    )
    patient = relationship("Patient", back_populates="examens")
