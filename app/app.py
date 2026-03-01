# UTILISAITON DE STREAMLIT POUR L'INTERFACE MOTEUR DE RECHERCHE RAG

import streamlit as st
from utils.rag_pipeline import RAGPipeline

# Titre et configuration de la page 
st.set_page_config(page_title="Recherche Sport", page_icon="⚽")
st.title("Recherche documents sport")

# Initialisation du processus RAG (vectorisation, recherche, génération)
@st.cache_resource
def init_rag():
    return RAGPipeline()

rag = init_rag()

# Champ de saisie pour la question de l'utilisateur
question = st.text_input("Votre question :")

# Bouton pour lancer la recherche lorsque l'utilisateur a saisi une question
if st.button("Rechercher") and question:

    # Affichage d'un message de chargement pendant le processus de recherche
    with st.spinner("Recherche..."):

        # Appel de la fonction query du processus RAG pour obtenir la réponse et les sources
        result = rag.query(question)
        st.markdown("### Réponse")
        st.write(result["answer"])
        
        # Affichage des sources utilisées pour générer la réponse
        if result["sources"]:
            with st.expander("Sources"):
                for source in set(result["sources"]):
                    st.write(f"- {source}")


# Lancer streamlit : streamlit run app/app.py