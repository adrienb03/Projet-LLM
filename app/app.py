# app/app.py
import streamlit as st
from utils.rag_pipeline import RAGPipeline

st.set_page_config(page_title="Recherche Sport", page_icon="⚽")
st.title("Recherche documents sport")

@st.cache_resource
def init_rag():
    return RAGPipeline()

rag = init_rag()

question = st.text_input("Votre question :")

if st.button("Rechercher") and question:
    with st.spinner("Recherche..."):
        result = rag.query(question)
        st.markdown("### Réponse")
        st.write(result["answer"])
        
        if result["sources"]:
            with st.expander("Sources"):
                for source in set(result["sources"]):
                    st.write(f"- {source}")

# Lancer streamlit : streamlit run app/app.py