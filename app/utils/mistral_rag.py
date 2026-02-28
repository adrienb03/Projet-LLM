import os
from mistralai import Mistral
from dotenv import load_dotenv

load_dotenv()

class MistralRAG:
    def __init__(self):
        self.client = Mistral(api_key=os.getenv("MISTRAL_API_KEY"))
    
    def embed(self, text):
        response = self.client.embeddings.create(
            model="codestral-embed",
            inputs=[text]
        )
        return response.data[0].embedding
    
    def generate(self, query, context):
        prompt = f"""Contexte: {context}
        
Question: {query}
Réponse:"""
        
        response = self.client.chat.complete(
            model="mistral-small-latest",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content