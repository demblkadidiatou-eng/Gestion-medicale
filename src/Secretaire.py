from sqlalchemy import Column, ForeignKey, Integer

from Utilisateur import Utilisateur


class Secretaire(Utilisateur):
    __tablename__ = "secretaires"

    # la secretaire est aussi un utilisateur, avec le meme id_u
    id_u = Column(
        Integer,
        ForeignKey("utilisateurs.id_u", ondelete="CASCADE"),
        primary_key=True,
    )

    # valeur enregistree dans role_mapping pour reconnaitre une secretaire
    __mapper_args__ = {"polymorphic_identity": "secretaire"}
