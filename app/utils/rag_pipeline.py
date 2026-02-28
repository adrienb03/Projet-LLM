from .qdrant_connector import QdrantConnector
from .mistral_rag import MistralRAG

class RAGPipeline:
    def __init__(self):
        self.qdrant = QdrantConnector()
        self.mistral = MistralRAG()
    
    def query(self, question):
        # 1. Vectoriser la question
        vector = self.mistral.embed(question)
        
        # 2. Chercher dans Qdrant
        results = self.qdrant.search(vector)
        
        # 3. Construire le contexte
        context = "\n\n".join([r.payload['text'] for r in results])
        
        # 4. Générer la réponse
        answer = self.mistral.generate(question, context)
        
        return {
            "answer": answer,
            "sources": [r.payload['source'] for r in results]
        }