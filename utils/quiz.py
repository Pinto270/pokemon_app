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
