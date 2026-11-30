import pandas as pd
import streamlit as st


class SearchPage:
    def __init__(self, chemin_donnees: str = "./donnees"):
        """
        Composant pour page de recherche. 

        Paramètre
            chemin_donnees: chemin du dossier des données
        """
        assert isinstance(chemin_donnees,str), f"chemin_donnees doit être un str, pas {type(chemin_donnees)}"
        self.pokedex = pd.read_csv(chemin_donnees+"/pokedex.csv",index_col=0)
        assert self.pokedex.index.names==["id"], "le pokédex doit avoir 'id' pour index"
        for col in ["generation","categorie","nom_fr","nom_en","sprite","type_1","type_2","stat_pv","stat_att","stat_def","stat_att_spe","stat_def_spe","stat_vit","stat_tot","pre_evolution","evolution","taille_m","poids_kg"]:
            assert col in self.pokedex.columns, f"le pokédex doit contenir la colonne '{col}'"

    def header(self):
        """
        Fonction qui affiche l'en-tête de la page. 
        """
        st.set_page_config(page_title="Recherche",page_icon="🔍")
        st.title("Recherche de Pokémons")

    def settings(self) -> bool:
        """
        Fonction qui affiche et enregistre les paramètres de la recherche. 
        
        Sortie
            si la recherche est initialisée
        """
        st.subheader("Paramètres de la recherche")
        if st.button("Rechercher"):
            return True
        else:
            return False

    def results(self):
        """
        Fonction qui affiche les résultats de la recherche. 
        """
        st.subheader("Résultats de la recherche")


search = SearchPage()
search.header()

with st.container():
    init = search.settings()

with st.container():
    if init:
        search.results()
    else:
        st.info("La recherche n'est pas lancée.")
