from sqlalchemy import Column, Date, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from database import Base


class Prescription(Base):
    __tablename__ = "prescriptions"

    # ordonnance rattachee a une consultation
    id_pr = Column(Integer, primary_key=True, autoincrement=True)
    date_p = Column(Date, nullable=False)
    description = Column(String(50), nullable=False)

    # la prescription disparait si sa consultation est supprimee
    id_c = Column(
        Integer,
        ForeignKey("consultations.id_c", ondelete="CASCADE"),
        nullable=False,
    )
    consultation = relationship("Consultation", back_populates="prescriptions")
