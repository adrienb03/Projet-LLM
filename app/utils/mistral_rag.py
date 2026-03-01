# MISTRAL POUR VECTORISER ET GENERER DES REPONSES A PARTIR DE DOCUMENTS VECTORISES

import os
from mistralai import Mistral
from dotenv import load_dotenv

load_dotenv()


# Classe pour gérer les interactions avec Mistral : vectorisation + génération de réponses
class MistralRAG:

    """
    Utilisation de Mistral pour vectoriser des documents : fonction embed ()
    Puis formuler une réponse à partir de ces vecteurs : fonction generate ()
    """


    # FONCTION 1 : Récupère une clé API pour initialser le client Mistral
    def __init__(self):
        self.client = Mistral(api_key=os.getenv("MISTRAL_API_KEY"))


    # FONCTION 2 : Conversion d'un texte en vecteur grâce à l'outil Mistral codestral-embed
    def embed(self, text):
        response = self.client.embeddings.create(
            model="codestral-embed",
            inputs=[text]
        )
        # Retourne le premier vecteur généré pour le texte donné en entrée
        return response.data[0].embedding
    

    # FONCTION 3 : Génère une réponse à partir d'une question et d'un contexte (le document vectorisé)
    def generate(self, query, context):

        # Construction du prompt en 3 parties : contexte (document vectorisé), question, réponse
        prompt = "Contexte: " + context + "\n\nQuestion: " + query + "\nRéponse:"

        # Utilisaiton du service chat du client Mistral (mistral-small-latest) pour générer une réponse
        response = self.client.chat.complete(
            model="mistral-small-latest",
            messages=[{"role": "user", "content": prompt}] # Message saisi par l'utilisateur
        )

        # Chosir la première réponse générée par le modèle et la retourner
        return response.choices[0].message.content