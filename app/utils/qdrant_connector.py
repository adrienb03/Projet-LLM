import os
from qdrant_client import QdrantClient
from dotenv import load_dotenv

load_dotenv()

class QdrantConnector:
    def __init__(self):
        self.client = QdrantClient(
            url=os.getenv("QDRANT_URL"),
            api_key=os.getenv("QDRANT_API_KEY")
        )
        self.collection_name = os.getenv("COLLECTION_NAME")
    
    def search(self, vector, limit=5):
        results = self.client.search(
            collection_name=self.collection_name,
            query_vector=vector,
            limit=limit
        )
        return results