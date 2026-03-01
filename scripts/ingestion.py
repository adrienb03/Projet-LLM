# SCRIPT D'INGESTION DES DOCUMENTS PDF

import os
from dotenv import load_dotenv
from qdrant_client import QdrantClient, models
from mistralai import Mistral  # OK pour 1.x
from pypdf import PdfReader
import uuid

load_dotenv()

# Récupération des identifiants
MISTRAL_API_KEY = os.getenv("MISTRAL_API_KEY")
QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")
COLLECTION_NAME = os.getenv("COLLECTION_NAME")

# Connexion Mistral et Qdrant
mistral = Mistral(api_key=MISTRAL_API_KEY)
qdrant = QdrantClient(url=QDRANT_URL, api_key=QDRANT_API_KEY)

# Dossier contenant les PDFs
DOSSIER_PDFS = "data/documents_sport/"

# Traitement de chaque PDF
for fichier in os.listdir(DOSSIER_PDFS):
    if not fichier.endswith('.pdf'):
        continue
        
    chemin_pdf = os.path.join(DOSSIER_PDFS, fichier)
    
    # 1. Extraction du texte
    reader = PdfReader(chemin_pdf)
    texte_complet = ""
    for page in reader.pages:
        texte_complet += page.extract_text() + "\n"
    
    # 2. Découpage en chunks (500 mots)
    mots = texte_complet.split()
    chunks = []
    for i in range(0, len(mots), 500):
        chunk = " ".join(mots[i:i+500])
        if len(chunk.split()) > 50:
            chunks.append(chunk)
    
    # 3. Vectorisation avec Mistral
    response = mistral.embeddings.create(
        model="codestral-embed",
        inputs=chunks
    )
    
    # 4. Préparation et envoi à Qdrant
    points = []
    for i, chunk in enumerate(chunks):
        points.append(
            models.PointStruct(
                id=str(uuid.uuid4()),
                vector=response.data[i].embedding,
                payload={
                    "text": chunk,
                    "source": fichier
                }
            )
        )
    
    # Envoi à Qdrant
    qdrant.upsert(
        collection_name=COLLECTION_NAME,
        points=points
    )
    print(f"{fichier}: {len(points)} chunks")

# Lancer le script d'ingestion : python scripts/ingestion.py