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
    def __init__(self):
        """
        """
        pass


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
