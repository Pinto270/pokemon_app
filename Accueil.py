import random
import pandas as pd
import streamlit as st
from streamlit_js_eval import streamlit_js_eval


window_width = streamlit_js_eval(js_expressions='window.innerWidth',default=704,key='WIDTH')

@st.dialog("🎉 Nouveautés")
def new_features(texte: str):
    """
    Fonction qui affiche les nouveautés (dernières fonctionnalités). 

    Entrée
        texte: texte à afficher
    """
    assert isinstance(texte,str), f"texte doit être un str, pas {type(texte)}"
    st.markdown(texte)
    if st.button("OK"):
        st.session_state.show_news = False
        st.rerun()

@st.fragment(run_every=5)
def image(df: pd.DataFrame):
    """
    Fonction qui affiche des Pokémons au hasard toutes les 5 secondes. 

    Entrée
        df: données (images des Pokémons)
    """
    assert isinstance(df,pd.DataFrame), f"df doit être un DataFrame, pas {type(df)}"
    with st.container(horizontal=True):
        for i in random.sample(df.index.to_list(),k=3):
            if window_width<500:
                st.image(pokedex.loc[i,"sprite"],width=100)
            else:
                st.image(pokedex.loc[i,"sprite"],width=200)

st.set_page_config(page_title="Accueil",page_icon="🏠")

if not ("show_news" in st.session_state):
    st.session_state.show_news = False

if st.session_state.show_news:
    new_features(
        """
        ### Nouvelles fonctionnalités
        - Fonctionnalité 1
        - Fonctionnalité 2
        """
    )


st.title("App Pokémon")

with st.container():
    st.text("Ce site contient 6 pages. Utilisez le menu sur la gauche pour passer d'une page à l'autre.")
    st.markdown("* **Quiz caractéristiques** : devinez le Pokémon à l'aide de caractéristiques.")
    st.markdown("* **Quiz description** : devinez le Pokémon à l'aide d'une description.")
    st.markdown("* **Quiz nom** : nommez le Pokémon le plus rapidement possible.")
    st.markdown("* **Pokédex** : informations sur tous les Pokémons.")
    st.markdown("* **Classements** : classements des Pokémons selon différentes variables.")
    st.markdown("* **Recherche** : recherche de Pokémons.")
    st.markdown("Les données proviennent de [Tyradex](https://tyradex.app) et de [PokéAPI](https://pokeapi.co).")

pokedex = pd.read_csv("donnees/pokedex.csv",index_col=0)
image(pokedex)
