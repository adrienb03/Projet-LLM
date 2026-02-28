# Imports
import streamlit as st

# Configuration de la page
st.set_page_config(page_title="Moteur de recherche", page_icon="🔍")

# Titre
st.title("Moteur de recherche")

# Barre de recherche
requete = st.text_input("Posez votre question :")

# Bouton de recherche
if st.button("Rechercher"):
    if requete:
        # Simuler une réponse (remplacé plus tard par Qdrant + Mistral)
        reponse_simulee = f"**Réponse à votre question :** \"{requete}\"\n\n"
        reponse_simulee += "Ceci est une réponse simulée en attendant l'intégration de Qdrant et Mistral."
        
        # Afficher la réponse
        st.write(reponse_simulee)
        
        # Simuler des sources
        with st.expander("Voir les sources"):
            st.write("- Source 1 : document A, page 3")
            st.write("- Source 2 : document B, page 12")
    else:
        st.warning("Veuillez entrer une question.")


# Lancer le code avec streamlit : python -m streamlit run app/app.py

