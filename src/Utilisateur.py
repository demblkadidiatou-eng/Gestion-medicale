from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from database import Base


class Utilisateur(Base):
    __tablename__ = "utilisateurs"

    # informations communes a tous les comptes qui utilisent l'application
    id_u = Column(Integer, primary_key=True, autoincrement=True)
    login = Column(String(50), nullable=False, unique=True)
    mot_de_passe = Column(String(50), nullable=False)
    role_mapping = Column(String(50), nullable=False)

    # un utilisateur peut etre la personne qui a cree ou gere plusieurs rendez-vous
    rendez_vous = relationship(
        "RendezVous",
        back_populates="utilisateur",
        cascade="all, delete-orphan",
    )

    # sqlalchemy utilise role_mapping pour savoir quelle sous-classe charger
    __mapper_args__ = {
        "polymorphic_on": role_mapping,
        "polymorphic_identity": "utilisateur",
    }
