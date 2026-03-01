# PROCESSUS DE QUESTION-REPONSE AVEC VECTORISATION, RECHERCHE ET GENERATION

from .qdrant_connector import QdrantConnector
from .mistral_rag import MistralRAG

# Classe pour organiser le processus RAG : vectorisation, recherche, génération
class RAGPipeline:

    # FONCTION 1 : Initialisation des connecteurs pour Qdrant et Mistral
    def __init__(self):
        self.qdrant = QdrantConnector()
        self.mistral = MistralRAG()
    
    # FONCTION 2 : Processus complet de question-réponse : vectorisation, recherche, génération
    def query(self, question):

        # 1. Vectoriser la question
        vector = self.mistral.embed(question)

        # 2. Chercher dans Qdrant
        results = self.qdrant.search(vector)

        # Si aucun résultat pertinent (score trop bas)
        if not results or results[0].score < 0.5:  # Seuil de confiance à 0.5
            return {
                "answer": "Je ne trouve pas cette information dans les documents disponibles.",
                "sources": []
            }

        # 3. Construire le contexte
        context = "\n\n".join([r.payload['text'] for r in results])

        # 4. Générer la réponse
        answer = self.mistral.generate(question, context)

        # 5. Retourner la réponse et les sources utilisées
        return {
            "answer": answer,
            "sources": [r.payload['source'] for r in results]
        }