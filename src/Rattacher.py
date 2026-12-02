from sqlalchemy import Column, ForeignKey, Integer

from database import Base


class Rattacher(Base):
    __tablename__ = "rattacher"

    # table d'association entre les medecins et les etablissements
    id_et = Column(
        Integer,
        ForeignKey("etablissements.id_et", ondelete="CASCADE"),
        primary_key=True,
    )
    id_m = Column(
        Integer,
        ForeignKey("medecins.id_m", ondelete="CASCADE"),
        primary_key=True,
    )
