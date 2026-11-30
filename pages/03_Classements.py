import random
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
from streamlit_js_eval import streamlit_js_eval


window_width = streamlit_js_eval(js_expressions='window.innerWidth',default=704,key='WIDTH')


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

    @st.fragment(run_every=5)
    def preview(self):
        """
        Fonction qui affiche un aperçu des classements. 
        """
        options = list(self.choices.keys())
        options.remove("Nb de Pokémons")
        var = random.choice(options)
        col = self.choices[var]["col"]
        amin, amax = self.pokedex[col].argmin(), self.pokedex[col].argmax()
        st.markdown(f"**{var}**")
        if window_width<500:
            with st.container(horizontal=True):
                st.markdown(f"#1 {self.pokedex.loc[amax,'nom_fr']}")
                st.space("stretch")
                st.markdown(f"#{self.pokedex.shape[0]} {self.pokedex.loc[amin,'nom_fr']}")
            with st.container(horizontal=True):
                st.image(self.pokedex.loc[amax,"sprite"],width=150)
                st.space("stretch")
                st.image(self.pokedex.loc[amin,"sprite"],width=150)
        else:
            col1, col2 = st.columns(2)
            with col1:
                st.markdown(f"#1 {self.pokedex.loc[amax,'nom_fr']}")
                st.image(self.pokedex.loc[amax,"sprite"],width=200)
            with col2:
                st.markdown(f"#{self.pokedex.shape[0]} {self.pokedex.loc[amin,'nom_fr']}")
                st.image(self.pokedex.loc[amin,"sprite"],width=200)

    def navigation(self):
        """
        Fonction qui gère la navigation dans les classements. 
        """
        self.general()
        self.by_generation()
        self.by_type()

    def general(self):
        """
        Fonction qui affiche le classement général. 
        """
        with st.container():
            st.subheader(self.choices[self.ranking]["desc"].replace(" par ",""))
            if self.ranking=="Nb de Pokémons":
                st.markdown(f"Total : {self.pokedex.shape[0]} Pokémons")
            else:
                col = self.choices[self.ranking]["col"]
                mean_val = self.pokedex[col].mean()
                fig, ax = plt.subplots()
                counts, bins, patches = ax.hist(self.pokedex[col],bins=20,rwidth=0.8)
                ax.bar_label(patches,padding=3)
                ax.set_ylim(top=max(counts)*1.10)
                ax.axvline(mean_val,color="Red",label="Moyenne : {:.2f}".format(mean_val))
                ax.set_title("Distribution de "+self.ranking)
                ax.set_xlabel(self.ranking)
                ax.set_ylabel("Nombre de Pokémons")
                fig.legend()
                st.pyplot(fig)
                rank = self.pokedex.sort_values(col,ascending=False)
                rank["rang"] = range(1,rank.shape[0]+1)
                col1, col2 = st.columns(2)
                with col1:
                    st.markdown("**Top 10**")
                    for i in rank.head(10).index:
                        with st.container(horizontal=True):
                            st.text(f"{rank.loc[i,"rang"]}. {rank.loc[i,"nom_fr"]}")
                            st.image(rank.loc[i,"sprite"],width=25)
                            st.text(rank.loc[i,col])
                with col2:
                    st.markdown("**Bottom 10**")
                    for i in rank.tail(10).index:
                        with st.container(horizontal=True):
                            st.text(f"{rank.loc[i,"rang"]}. {rank.loc[i,"nom_fr"]}")
                            st.image(rank.loc[i,"sprite"],width=25)
                            st.text(rank.loc[i,col])

    def by_generation(self):
        """
        Fonction qui affiche le classement des générations. 
        """
        with st.expander("Générations"):
            st.subheader(self.choices[self.ranking]["desc"]+"génération")
            col = self.choices[self.ranking]["col"]
            if self.ranking=="Nb de Pokémons":
                rank = self.pokedex[["generation",col]].groupby("generation").count().sort_values(col,ascending=True).reset_index()
            else:
                rank = self.pokedex[["generation",col]].groupby("generation").mean().sort_values(col,ascending=True).reset_index()
            rank["generation"] = rank["generation"].astype(str)
            rank.rename(columns={col: self.ranking},inplace=True)
            fig, ax = plt.subplots()
            bars = ax.barh(rank["generation"],rank[self.ranking])
            if self.ranking=="Nb de Pokémons":
                ax.bar_label(bars,padding=5)
            else:
                ax.bar_label(bars,padding=5,fmt="%.2f")
            ax.set_xlim(right=max(rank[self.ranking])*1.15)
            ax.set_xlabel(self.ranking)
            st.pyplot(fig)

    def by_type(self):
        """
        Fonction qui affiche le classement des types. 
        """
        with st.expander("Types"):
            st.subheader(self.choices[self.ranking]["desc"]+"type")
            self.pokedex["type_aj"] = None
            for i in self.pokedex.index:
                if self.pokedex.loc[i,"type_2"]==self.pokedex.loc[i,"type_2"]:
                    temp = [self.pokedex.loc[i,"type_1"],self.pokedex.loc[i,"type_2"]]
                    temp.sort()
                    self.pokedex.loc[i,"type_aj"] = "-".join(temp)
                else:
                    self.pokedex.loc[i,"type_aj"] = self.pokedex.loc[i,"type_1"]
            col = self.choices[self.ranking]["col"]
            if self.ranking=="Nb de Pokémons":
                rank = self.pokedex[["type_aj",col]].groupby("type_aj").count().sort_values(col,ascending=True).reset_index()
            else:
                rank = self.pokedex[["type_aj",col]].groupby("type_aj").mean().sort_values(col,ascending=True).reset_index()
            rank.rename(columns={col: self.ranking},inplace=True)
            fig1, ax1 = plt.subplots()
            bars1 = ax1.barh(rank["type_aj"].tail(10),rank[self.ranking].tail(10))
            if self.ranking=="Nb de Pokémons":
                ax1.bar_label(bars1,padding=5)
            else:
                ax1.bar_label(bars1,padding=5,fmt="%.2f")
            ax1.set_xlim(right=max(rank[self.ranking].tail(10))*1.15)
            ax1.set_xlabel(self.ranking)
            ax1.set_ylabel("Top 10")
            st.pyplot(fig1)
            fig2, ax2 = plt.subplots()
            bars2 = ax2.barh(rank["type_aj"].head(10),rank[self.ranking].head(10))
            if self.ranking=="Nb de Pokémons":
                ax2.bar_label(bars2,padding=5)
            else:
                ax2.bar_label(bars2,padding=5,fmt="%.2f")
            ax2.set_xlim(right=max(rank[self.ranking].head(10))*1.15)
            ax2.set_xlabel(self.ranking)
            ax2.set_ylabel("Bottom 10")
            st.pyplot(fig2)


rankings = RankingsPage()
rankings.header()

with st.sidebar:
    init = rankings.settings()

with st.container():
    if init:
        rankings.navigation()
    else:
        st.info("Aucun classement n'est sélectionné.")
        rankings.preview()
