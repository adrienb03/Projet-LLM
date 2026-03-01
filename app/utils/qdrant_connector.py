# QDRANT POUR RECHERCHER DES DOCUMENTS VECTORISES

import os
from qdrant_client import QdrantClient
from dotenv import load_dotenv

load_dotenv()

# Classe pour gérer les interactions avec Qdrant : recherche de documents vectorisés
class QdrantConnector:

    """
    Utilisation de Qdrant pour rechercher des documents vectorisés : fonction search ()
    """

    # FONCTION 1 : Récupère une clé API pour initialser le client Qdrant et le nom de la collection à utiliser
    def __init__(self):
        self.client = QdrantClient(
            url=os.getenv("QDRANT_URL"),
            api_key=os.getenv("QDRANT_API_KEY")
        )
        self.collection_name = os.getenv("COLLECTION_NAME")
    

    # FONCTION 2 : Recherche des documents similaires à un vecteur donné en entrée, retourne les résultats
    def search(self, vector, limit=5):
        results = self.client.search(
            collection_name=self.collection_name,
            query_vector=vector,
            limit=limit
        )
        return results