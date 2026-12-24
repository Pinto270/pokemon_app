import time
import random
import pandas as pd
import streamlit as st
from utils.quiz import NamingRound, increment, decrement


class NamingPage:
    def __init__(self, chemin_donnees: str = "./donnees"):
        """
        Composant pour quiz Pokémon (description). 

        Paramètre
            chemin_donnees: chemin du dossier des données
        """
        assert isinstance(chemin_donnees,str), f"chemin_donnees doit être un str, pas {type(chemin_donnees)}"
        self.pokedex = pd.read_csv(chemin_donnees+"/pokedex.csv",index_col=0)
        assert self.pokedex.index.names==["id"], "le pokédex doit avoir 'id' pour index"
        for col in ["nom_fr","nom_en","sprite","generation"]:
            assert col in self.pokedex.columns, f"le pokédex doit contenir la colonne '{col}'"
        self.generation_list = self.pokedex.generation.unique()
        self.finished = False

    def header(self):
        """
        Fonction qui affiche l'en-tête de la page. 
        """
        st.set_page_config(page_title="Quiz nom",page_icon="⏱️")
        st.title("Nommez le Pokémon le plus rapidement possible!")

    def settings(self) -> bool:
        """
        Fonction qui affiche et enregistre les réglages. 

        Sortie
            si le quiz est initialisé
        """
        st.header("Réglages de la partie")
        gens = st.multiselect("Si vous voulez une ou plusieurs génération(s) en particulier",options=self.generation_list,default=None,placeholder="Sélectionner une ou plusieurs générations(s)")
        if len(gens)>0:
            self.pokedex = self.pokedex[self.pokedex.generation.isin(gens)]
        full_list = self.pokedex.index.to_list()
        self.nb_rondes = st.number_input("Nombre de rondes",min_value=1,max_value=len(full_list),value=min(10,len(full_list)))
        language = st.selectbox("Langue",options=["Français","Anglais"])
        if language=="Anglais":
            col = "nom_en"
        else:
            col = "nom_fr"
        if st.button("Lancer la partie"):
            random.shuffle(full_list)
            st.session_state.indice = 0
            st.session_state.score = 0
            st.session_state.good = 0
            st.session_state.starts = [None]*self.nb_rondes
            st.session_state.colors_css = []
            self.pokemons = []
            for i,choix in enumerate(full_list[:self.nb_rondes]):
                temp = full_list.copy()
                temp.remove(choix)
                choices = random.choices(temp,k=3)+[choix]
                random.shuffle(choices)
                self.pokemons.append(NamingRound(i,self.pokedex.loc[choix,col],self.pokedex.loc[choix,"sprite"],[self.pokedex.loc[c,col] for c in choices]))
            return True
        else:
            return False

    @st.fragment
    def navigation(self):
        """
        Fonction qui gère la navigation dans le quiz. 
        """
        st.progress((st.session_state.indice+1)/self.nb_rondes,"Progession de la partie")
        st.text("")
        st.markdown(f"**Pokémon #{st.session_state.indice+1}**")
        pokemon = self.pokemons[st.session_state.indice]
        pokemon.show()
        st.subheader(f"Score : {st.session_state.score} ({st.session_state.good}/{self.nb_rondes})")
        if st.session_state.indice==self.nb_rondes-1 and pokemon.answer is not None:
            self.finished = True
        if self.finished:
            st.info("Partie terminée")
            with st.container(horizontal=True):
                st.button("< Précédent",on_click=decrement)
                st.space("stretch")
                st.button("Suivant >",on_click=increment,kwargs={"borne_sup": self.nb_rondes-1})
        else:
            st.button("Suivant >",on_click=increment,kwargs={"borne_sup": self.nb_rondes-1},disabled=pokemon.answer is None)
        st.html(f"<style>{'\n'.join(st.session_state.colors_css)}</style>")


if not ("colors_css" in st.session_state):
    st.session_state.colors_css = ""


quiz = NamingPage()
quiz.header()

with st.sidebar:
    init = quiz.settings()

if init:
    with st.spinner("Début de la partie dans 5 secondes",show_time=True):
        time.sleep(5)
    quiz.navigation()
else:
    st.info("La partie n'est pas lancée.")
