import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt


class RankingsPage:
    def __init__(self, chemin_donnees: str = "./donnees"):
        """
        Composant pour page de classements. 

        Paramètre
            chemin_donnees: chemin du dossier des données
        """
        assert isinstance(chemin_donnees,str), f"chemin_donnees doit être un str, pas {type(chemin_donnees)}"
        self.pokedex = pd.read_csv(chemin_donnees+"/pokedex.csv")
        for col in ["id","generation","nom_fr","type_1","type_2","stat_pv","stat_att","stat_def","stat_att_spe","stat_def_spe","stat_vit","stat_tot","taille_m","poids_kg"]:
            assert col in self.pokedex.columns, f"le pokédex doit contenir la colonne '{col}'"

    def header(self):
        """
        Fonction qui affiche l'en-tête de la page. 
        """
        st.set_page_config(page_title="Classements",page_icon="🏆")
        st.title("Classements")

    def settings(self) -> bool:
        """
        Fonction qui affiche et enregistre les réglages. 

        Sortie
            si les classements sont initialisés
        """
        st.header("Sélectionner un classement")
        self.choices = {
            "Nb de Pokémons": {"col": "id", "desc": "Nombre de Pokémons par "},
            "Taille": {"col": "taille_m", "desc": "Taille (en m) par "},
            "Poids": {"col": "poids_kg", "desc": "Poids (en kg) par "},
            "PV": {"col": "stat_pv", "desc": "Stat de PV par "},
            "Attaque": {"col": "stat_att", "desc": "Stat d'attaque par "},
            "Défense": {"col": "stat_def", "desc": "Stat de défense par "},
            "Attaque spéciale": {"col": "stat_att_spe", "desc": "Stat d'attaque spéciale par "},
            "Défense spéciale": {"col": "stat_def_spe", "desc": "Stat de défense spéciale par "},
            "Vitesse": {"col": "stat_vit", "desc": "Stat de vitesse par "},
            "Total des stats": {"col": "stat_tot", "desc": "Total des stats par "}
        }
        self.ranking = st.selectbox("Classement",options=self.choices.keys(),placeholder="Sélectionner un classement")
        if st.button("Sélectionner"):
            return True
        else:
            return False

    def navigation(self):
        """
        Fonction qui gère la navigation dans les classements. 
        """
        self.by_generation()

    def by_generation(self):
        """
        Fonction qui affiche le classement des générations. 
        """
        with st.expander("Générations"):
            col = self.choices[self.ranking]["col"]
            st.subheader(self.choices[self.ranking]["desc"]+"génération")
            if self.ranking=="Nb de Pokémons":
                rank = self.pokedex[["generation",col]].groupby("generation").count().sort_values(col,ascending=True).reset_index()
            else:
                col = self.choices[self.ranking]["col"]
                rank = self.pokedex[["generation",col]].groupby("generation").mean().sort_values(col,ascending=True).reset_index()
            rank["generation"] = rank["generation"].astype(str)
            rank.rename(columns={col: self.ranking},inplace=True)
            fig, ax = plt.subplots()
            bars = ax.barh(rank["generation"],rank[self.ranking])
            ax.bar_label(bars,padding=5)
            ax.set_xlim(right=max(rank[self.ranking])*1.10)
            ax.set_xlabel(self.ranking)
            st.pyplot(fig)


rankings = RankingsPage()
rankings.header()

with st.sidebar:
    init = rankings.settings()

with st.container():
    if init:
        rankings.navigation()
    else:
        st.info("Aucun classement n'est sélectionné.")
