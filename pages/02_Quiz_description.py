import random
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


class DescriptionPage:
    def __init__(self, chemin_donnees: str = "./donnees"):
        """
        Composant pour quiz Pokémon (description). 

        Paramètre
            chemin_donnees: chemin du dossier des données
        """
        assert isinstance(chemin_donnees,str), f"chemin_donnees doit être un str, pas {type(chemin_donnees)}"
        self.pokedex = pd.read_csv(chemin_donnees+"/pokedex.csv",index_col=0)
        assert self.pokedex.index.names==["id"], "le pokédex doit avoir 'id' pour index"
        for col in ["nom_fr","sprite","generation","desc_black","desc_white","desc_x","desc_y","desc_omega-ruby","desc_alpha-sapphire","desc_lets-go-pikachu","desc_lets-go-eevee","desc_sword","desc_shield","desc_brilliant-diamond","desc_shining-pearl","desc_scarlet","desc_violet","desc_legends-za","desc_sun","desc_moon","desc_ultra-sun","desc_ultra-moon","desc_legends-arceus"]:
            assert col in self.pokedex.columns, f"le pokédex doit contenir la colonne '{col}'"
        self.generation_list = self.pokedex.generation.unique()
        self.finished = False

    def header(self):
        """
        Fonction qui affiche l'en-tête de la page. 
        """
        st.set_page_config(page_title="Quiz description",page_icon="📖")
        st.title("Devinez le Pokémon à l'aide d'une description!")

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
        if st.button("Lancer la partie"):
            random.shuffle(full_list)
            st.session_state.indice = 0
            st.session_state.score = 0
            self.multiple_choices = self.pokedex.nom_fr.to_list()
            self.multiple_choices.sort()
            self.clues = [False]*self.nb_rondes
            self.answers = []
            self.pokemons = []
            for choix in full_list:
                var = random.choice(["desc_black","desc_white","desc_x","desc_y","desc_omega-ruby","desc_alpha-sapphire","desc_lets-go-pikachu","desc_lets-go-eevee","desc_sword","desc_shield","desc_brilliant-diamond","desc_shining-pearl","desc_scarlet","desc_violet","desc_legends-za","desc_sun","desc_moon","desc_ultra-sun","desc_ultra-moon","desc_legends-arceus"])
                desc = self.pokedex.loc[choix,var]
                count = 1
                while desc!=desc and count<5:
                    var = random.choice(["desc_black","desc_white","desc_x","desc_y","desc_omega-ruby","desc_alpha-sapphire","desc_lets-go-pikachu","desc_lets-go-eevee","desc_sword","desc_shield","desc_brilliant-diamond","desc_shining-pearl","desc_scarlet","desc_violet","desc_legends-za","desc_sun","desc_moon","desc_ultra-sun","desc_ultra-moon","desc_legends-arceus"])
                    desc = self.pokedex.loc[choix,var]
                    count += 1
                if desc==desc:
                    self.pokemons.append({"nom": self.pokedex.loc[choix,"nom_fr"], "sprite": self.pokedex.loc[choix,"sprite"], "generation": self.pokedex.loc[choix,"generation"], "var": var, "desc": desc})
                if len(self.pokemons)==self.nb_rondes:
                    break
            return True
        else:
            return False

    @st.fragment
    def navigation(self):
        """
        Fonction qui gère la navigation dans le quiz. 
        """
        if self.finished:
            self.end_view()
        else:
            self.quiz_view()

    def quiz_view(self):
        """
        Fonction qui affiche une ronde (vue quiz). 
        """
        st.progress((st.session_state.indice+1)/self.nb_rondes,"Progession de la partie")
        st.text("")
        st.markdown(f"**Pokémon #{st.session_state.indice+1}**")
        pokemon = self.pokemons[st.session_state.indice]
        desc = pokemon["desc"].replace(pokemon["nom"],"###").replace(pokemon["nom"].lower(),"###")
        st.text(desc)
        if st.checkbox("Indice...",key=f"clue_quiz_{st.session_state.indice}"):
            self.clues[st.session_state.indice] = True
            st.markdown(f"**Génération** : {pokemon['generation']}")
            st.markdown(f"**Première lettre** : {pokemon['nom'][0]}")
        st.text("")
        answer = st.selectbox("Votre réponse :",options=self.multiple_choices,index=None,key=f"answer_{st.session_state.indice}",help="Sélectionnez votre réponse, puis cliquez sur 'Soumettre'.",placeholder="Sélectionner un Pokémon")
        if st.button("Soumettre",disabled=answer is None):
            if len(self.answers)==st.session_state.indice:
                self.answers.append(answer)
                if answer==pokemon["nom"]:
                    if self.clues[st.session_state.indice]:
                        st.text("Bonne réponse! +1 point")
                        plus_one(self.nb_rondes*2)
                    else:
                        st.text("Bonne réponse! +2 points")
                        plus_two(self.nb_rondes*2)
                else:
                    st.text("Mauvaise réponse...")
            st.subheader(pokemon["nom"])
            st.image(pokemon["sprite"],width=250)
            st.markdown(f"La description provient de *Pokémon {pokemon['var'].replace('desc_','')}*.")
            st.text("")
            st.subheader("Score : {}/{} ({:.1f}%)".format(st.session_state.score,2*self.nb_rondes,100*st.session_state.score/(2*self.nb_rondes)))
            if st.session_state.indice==self.nb_rondes-1:
                self.finished = True
                st.info("Partie terminée")
                st.button("< Précédent",on_click=decrement)
            else:
                st.button("Suivant >",on_click=increment,kwargs={"borne_sup": self.nb_rondes-1})

    def end_view(self):
        """
        Fonction qui affiche une ronde (vue finale). 
        """
        st.markdown(f"**Pokémon #{st.session_state.indice+1}**")
        pokemon = self.pokemons[st.session_state.indice]
        desc = pokemon["desc"].replace(pokemon["nom"],"###").replace(pokemon["nom"].lower(),"###")
        st.text(desc)
        if st.checkbox("Indice...",key=f"clue_quiz_{st.session_state.indice}"):
            self.clues[st.session_state.indice] = True
            st.markdown(f"**Génération** : {pokemon['generation']}")
            st.markdown(f"**Première lettre** : {pokemon['nom'][0]}")
        st.text("")
        answer = st.selectbox("Votre réponse :",options=[self.answers[st.session_state.indice]],key=f"answer_{st.session_state.indice}",help="Sélectionnez votre réponse, puis cliquez sur 'Soumettre'.",placeholder="Sélectionner un Pokémon")
        if answer==pokemon["nom"]:
            if self.clues[st.session_state.indice]:
                st.text("Bonne réponse! +1 point")
            else:
                st.text("Bonne réponse! +2 points")
        else:
            st.text("Mauvaise réponse...")
        st.subheader(pokemon["nom"])
        st.image(pokemon["sprite"],width=250)
        st.markdown(f"La description provient de *Pokémon {pokemon['var'].replace('desc_','')}*.")
        st.text("")
        st.subheader("Score : {}/{} ({:.1f}%)".format(st.session_state.score,2*self.nb_rondes,100*st.session_state.score/(2*self.nb_rondes)))
        st.info("Partie terminée")
        with st.container(horizontal=True):
            st.button("< Précédent",on_click=decrement)
            st.space("stretch")
            st.button("Suivant >",on_click=increment,kwargs={"borne_sup": self.nb_rondes-1})


quiz = DescriptionPage()
quiz.header()

with st.sidebar:
    init = quiz.settings()

if init:
    quiz.navigation()
else:
    st.info("La partie n'est pas lancée.")
