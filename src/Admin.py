from sqlalchemy import Column, ForeignKey, Integer

from Utilisateur import Utilisateur


class Admin(Utilisateur):
    __tablename__ = "admins"

    # l'admin reprend le meme identifiant que son entree dans utilisateurs
    id_u = Column(
        Integer,
        ForeignKey("utilisateurs.id_u", ondelete="CASCADE"),
        primary_key=True,
    )

    # valeur enregistree dans role_mapping pour reconnaitre un admin
    __mapper_args__ = {"polymorphic_identity": "admin"}
