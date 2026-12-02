from sqlalchemy import Column, ForeignKey, Integer
from sqlalchemy.orm import relationship

from Utilisateur import Utilisateur


class MedecinUser(Utilisateur):
    __tablename__ = "medecin_users"

    # ce compte herite des identifiants et du mot de passe de utilisateur
    id_u = Column(
        Integer,
        ForeignKey("utilisateurs.id_u", ondelete="CASCADE"),
        primary_key=True,
    )
    # chaque compte medecin est relie a un seul medecin physique
    id_m = Column(
        Integer,
        ForeignKey("medecins.id_m", ondelete="CASCADE"),
        nullable=False,
        unique=True,
    )

    medecin_physique = relationship("Medecin", back_populates="compte_utilisateur")

    # valeur enregistree dans role_mapping pour reconnaitre un compte medecin
    __mapper_args__ = {"polymorphic_identity": "medecin_user"}
