# UTILISAITON DE STREAMLIT POUR L'INTERFACE MOTEUR DE RECHERCHE RAG

import streamlit as st
from utils.rag_pipeline import RAGPipeline
import os

# Titre et configuration de la page 
st.set_page_config(page_title="Recherche Sport", page_icon="⚽")
st.title("Recherche documents sport")

# Initialisation du processus RAG (vectorisation, recherche, génération)
@st.cache_resource
def init_rag():
    return RAGPipeline()

rag = init_rag()


# Initialiser l'état de session pour conserver le dernier résultat
if 'result' not in st.session_state:
    st.session_state['result'] = None
if 'last_question' not in st.session_state:
    st.session_state['last_question'] = ''


# Champ de saisie pour la question de l'utilisateur
question = st.text_input("Votre question :")


# Bouton pour lancer la recherche lorsque l'utilisateur a saisi une question
if st.button("Rechercher") and question:
    with st.spinner("Recherche..."):
        # Appel de la fonction query du processus RAG pour obtenir la réponse et les sources
        result = rag.query(question)
        # Sauvegarder le résultat et la question dans l'état de session pour persister entre les reruns
        st.session_state['result'] = result
        st.session_state['last_question'] = question


# Vérification du résultat et affichage
result = st.session_state.get('result')
if result:
    st.markdown("### Réponse")
    st.write(result.get("answer", ""))

    # Affichage des sources
    if result.get("sources"):

        # Affichage des sources dans un encart dédié
        with st.expander("Sources"):

            # Éviter d'afficher deux fois la même source
            data_dir = "data/documents_sport"
            seen = set()
            for i, src in enumerate(result["sources"]):
                if src in seen:
                    continue
                seen.add(src)               
                path = os.path.join(data_dir, src)

                # Si le fichier est dans la base de données on crée un bouton de téléchargement
                if os.path.exists(path):
                    with open(path, "rb") as f:
                        pdf = f.read()
                    st.write(f"- 📄 {src}")
                    st.download_button("Télécharger", data=pdf, file_name=src, mime="application/pdf", key=f"dl_{i}")


# Lancer streamlit : streamlit run app/app.py