# conda activate Exo_Big_Data
# streamlit run TP_Streamlit.py

# importation des bibliothèques
import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import time


st.write("Hello, Streamlit !")

# Title and subbtitles
st.title("My first streamlit - jour 5")
st.subheader("liste des fonctionnalités de Streamlit")
st.markdown("this is a markdown text, **bold** and *italic*")

# utilisation de la sidebar
st.sidebar.header("Options")
nom = st.sidebar.text_input("Entrez votre prénom")
if nom:
    st.sidebar.success(f"Bonjour, {nom} !")

# choix dans une liste déroulante
graphe_type = st.sidebar.selectbox("Type de Graphique", ["ligne", "barre", "aucun"])

# chargement de fichier
uploaded_file = st.file_uploader("choisir un fichier CSV", type = "csv")
if uploaded_file is not None:

    # récupération des données
    st.write("fichier importé avec succes !")
    df = pd.read_csv(uploaded_file)     # lecture du fichier
    st.dataframe(df.head())             # affichage des premieres lignes

    # Analyse des données sous forme de graphique
    if graphe_type != "aucun" :
        if graphe_type == "ligne" :
            st.line_chart(df.select_dtypes(include = 'number'))
        elif graphe_type == "barre" :
            st.bar_chart(df.select_dtypes(include = 'number'))

# slider pour selectionner une valeur
age = st.slider("selectionner votre age", 0, 100, 5)
st.write(f"votre age est : {age}")

# checkbox
if st.checkbox("Afficher un message secret") :
    st.write("Voici le message secret : Streamlit est top !!")

# spinner pur simuler une tache en cours
if st.button("Lancer une tache longue") :
    with st.spinner("Traitement en cours ...") :
        time.sleep(5)
    st.success("Tache terminée !")

