import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Charge les paramètres locaux depuis le fichier .env (non versionné).
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise RuntimeError(
        "DATABASE_URL est manquant. Copiez .env.example vers .env "
        "et renseignez votre connexion MySQL."
    )

engine = create_engine(DATABASE_URL, echo=False)
Session_factory = sessionmaker(bind=engine)
session = Session_factory()
Base = declarative_base()
