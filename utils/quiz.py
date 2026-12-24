import time
import numpy as np
import pandas as pd
import streamlit as st


def increment(borne_sup: int):
    """
    Fonction qui incrémente l'indice de navigation. 

    Entrée
        borne_sup: borne supérieure de navigation
    """
    assert isinstance(borne_sup,int), f"borne_sup doit être un int, pas {type(borne_sup)}"
    st.session_state.indice = min(borne_sup,st.session_state.indice+1)


def decrement(borne_inf: int = 0):
    """
    Fonction qui décrémente l'indice de navigation. 
    
    Entrée
        borne_inf: borne inférieure de navigation
    """
    assert isinstance(borne_inf,int), f"borne_inf doit être un int, pas {type(borne_inf)}"
    st.session_state.indice = max(borne_inf,st.session_state.indice-1)


def plus_one(borne_sup: int):
    """
    Fonction qui incrémente le score de 1. 
    
    Entrée
        borne_sup: borne supérieure du score
    """
    assert isinstance(borne_sup,int), f"borne_sup doit être un int, pas {type(borne_sup)}"
    st.session_state.score = min(borne_sup,st.session_state.score+1)


def plus_two(borne_sup: int):
    """
    Fonction qui incrémente le score de 2. 
    
    Entrée
        borne_sup: borne supérieure du score
    """
    assert isinstance(borne_sup,int), f"borne_sup doit être un int, pas {type(borne_sup)}"
    st.session_state.score = min(borne_sup,st.session_state.score+2)


class NamingRound:
    def __init__(self, numero: int, nom: str, image: str, choix: list[str]):
        """
        Composant pour 1 ronde du quiz de nom (nommer le Pokémon). 

        Paramètres
            numero: numéro de la ronde
            nom: nom du Pokémon à deviner
            image: URL de l'image du Pokémon à deviner
            choix: choix de réponse (4, doit contenir le Pokémon à deviner)
        """
        assert isinstance(numero,int), f"numero doit être un int, pas {type(numero)}"
        assert numero>=0, "numero doit être supérieur ou égal à 0"
        assert isinstance(nom,str), f"nom doit être un str, pas {type(nom)}"
        assert isinstance(image,str), f"image doit être un str, pas {type(image)}"
        assert isinstance(choix,(list,tuple)), f"choix doit être une list, pas {type(choix)}"
        assert len(choix)==4, f"il doit y avoir 4 choix de réponse, pas {len(choix)}"
        assert nom in choix, f"{nom} doit être dans les choix"
        self.number = numero
        self.name = nom
        self.image = image
        self.choices = choix.copy()
        self.answer = None
        self.answer_time = None
        self.score = 0

    def _show_unanswered(self):
        """
        Fonction qui affiche la ronde (si elle n'a pas été répondue).
        """
        if st.session_state.starts[self.number] is None:
            st.session_state.starts[self.number] = time.perf_counter()
        with st.container(horizontal_alignment="center"):
            st.image(self.image,width=350)
        with st.container(horizontal=True,horizontal_alignment="center"):
            opt0 = st.button(self.choices[0])
            opt1 = st.button(self.choices[1])
        with st.container(horizontal=True,horizontal_alignment="center"):
            opt2 = st.button(self.choices[2])
            opt3 = st.button(self.choices[3])
        if opt0:
            self.answer = self.choices[0]
        elif opt1:
            self.answer = self.choices[1]
        elif opt2:
            self.answer = self.choices[2]
        elif opt3:
            self.answer = self.choices[3]
        if self.answer is not None:
            self.answer_time = time.perf_counter()-st.session_state.starts[self.number]
            if self.answer==self.name:
                self.score = int(50+5*max(0,10-self.answer_time))
                st.session_state.score += self.score
                st.session_state.good += 1
                st.text("")
                st.text(f"Bonne réponse! +{self.score} points ({self.answer_time:.2f} secondes)")
            else:
                st.text("")
                st.text("Mauvaise réponse...")
                st.session_state.colors_css.append(f".st-key-round_{hash(self.name+'-'+self.answer)} {{ background-color: red !important; }}")
            st.session_state.colors_css.append(f".st-key-round_{hash(self.name+'-'+self.name)} {{ background-color: green !important; }}")

    def _show_answered(self):
        """
        Fonction qui affiche la ronde (si elle a été répondue).
        """
        with st.container(horizontal_alignment="center"):
            st.image(self.image,width=350)
        with st.container(horizontal=True,horizontal_alignment="center"):
            with st.container(border=True,key=f"round_{hash(self.name+'-'+self.choices[0])}",width="content"):
                st.text(self.choices[0])
            with st.container(border=True,key=f"round_{hash(self.name+'-'+self.choices[1])}",width="content"):
                st.text(self.choices[1])
        with st.container(horizontal=True,horizontal_alignment="center"):
            with st.container(border=True,key=f"round_{hash(self.name+'-'+self.choices[2])}",width="content"):
                st.text(self.choices[2])
            with st.container(border=True,key=f"round_{hash(self.name+'-'+self.choices[3])}",width="content"):
                st.text(self.choices[3])
        if self.answer==self.name:
            st.text("")
            st.text(f"Bonne réponse! +{self.score} points ({self.answer_time:.2f} secondes)")
        else:
            st.text("")
            st.text("Mauvaise réponse...")

    def show(self):
        """
        Fonction qui affiche la ronde. 
        """
        if self.answer is None:
            self._show_unanswered()
        else:
            self._show_answered()


def quantile_grouping(donnees: pd.Series, nb_bins: int = 10) -> np.ndarray:
    """
    Fonction qui regroupe les données dans des bins (populations égales)

    Entrées
        donnees: données à regrouper
        nb_bins: nombre de bins
    
    Sortie
        bins de toutes les données
    """
    assert isinstance(donnees,pd.Series), f"donnees doit être une Series, pas {type(donnees)}"
    assert isinstance(nb_bins,int), f"nb_bins doit être un int, pas {type(nb_bins)}"
    buckets = np.quantile(donnees,np.arange(0,1+1/nb_bins,1/nb_bins))
    buckets[-1] += 1
    bins = [f"[{buckets[i]:.1f}, {buckets[i+1]:.1f})" for i in range(len(buckets)-1)]
    return np.select([donnees<i for i in buckets[1:]],[bins[i] for i in range(len(buckets)-1)],None)
