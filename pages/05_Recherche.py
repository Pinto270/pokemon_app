import yaml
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
        for col in ["generation","categorie","nom_fr","nom_en","sprite","type_1","type_2","stat_pv","stat_att","stat_def","stat_att_spe","stat_def_spe","stat_vit","stat_tot","pre_evolution","evolution","taille_m","poids_kg","bebe","legendaire","mythique","diff_genres"]:
            assert col in self.pokedex.columns, f"le pokédex doit contenir la colonne '{col}'"
        self.pokedex["type_aj"] = ""
        for i in self.pokedex.index:
            if self.pokedex.loc[i,"type_2"]==self.pokedex.loc[i,"type_2"]:
                temp = [self.pokedex.loc[i,"type_1"],self.pokedex.loc[i,"type_2"]]
                temp.sort()
                self.pokedex.loc[i,"type_aj"] = "-".join(temp)
            else:
                self.pokedex.loc[i,"type_aj"] = self.pokedex.loc[i,"type_1"]
        self.pokedex["nom_fr_lower"] = self.pokedex["nom_fr"].str.lower()
        self.pokedex["nom_en_lower"] = self.pokedex["nom_en"].str.lower()
        with open(chemin_donnees+"/const.yaml","r") as f:
            const = yaml.safe_load(f)
        assert "types" in const, "les constantes doivent contenir 'types'"
        assert isinstance(const["types"],(list,tuple)), f"les types doivent être une list, pas {type(const['types'])}"
        self.types_list = const["types"]
        self.types = pd.read_csv(chemin_donnees+"/types.csv")
        for col in ["nom_fr","sprite"]+self.types_list:
            assert col in self.types.columns, f"les types doit contenir la colonne '{col}'"
        self.types.set_index("nom_fr",inplace=True)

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
        with st.container(border=True):
            gen = st.selectbox("Génération",options=self.pokedex.generation.unique(),index=None,help="Sélectionner une génération",placeholder="Sélectionner une génération")
        with st.container(border=True,horizontal=True):
            name_fr = st.text_input("Nom français contient",help="Entrer un nom ou un extrait de nom",placeholder="Entrer un nom ou un extrait de nom")
            name_en = st.text_input("Nom anglais contient",help="Entrer un nom ou un extrait de nom",placeholder="Entrer un nom ou un extrait de nom")
        with st.container(border=True):
            with st.container(horizontal=True):
                type_1 = st.selectbox("Type",options=self.types_list,index=None,help="Sélectionner un type",placeholder="Sélectionner un type")
                type_2 = st.selectbox("Type additionnel",options=[t for t in self.types_list if t!=type_1],index=None,help="Sélectionner un type",placeholder="Sélectionner un type",disabled=type_1 is None)
            exact_type = st.toggle("Type exact",disabled=type_1 is None)
        with st.container(border=True,horizontal=True):
            has_pre = st.selectbox("A une pré-évolution?",options=["Oui","Non"],index=None,help="Sélectionner une option",placeholder="Sélectionner une option")
            has_evo = st.selectbox("A une évolution?",options=["Oui","Non"],index=None,help="Sélectionner une option",placeholder="Sélectionner une option")
        with st.container(horizontal=True):
            with st.container(border=True):
                is_legendary = st.selectbox("Est un Pokémon légendaire?",options=["Oui","Non"],index=None,help="Sélectionner une option",placeholder="Sélectionner une option")
            with st.container(border=True):
                is_mythical = st.selectbox("Est un Pokémon mythique?",options=["Oui","Non"],index=None,help="Sélectionner une option",placeholder="Sélectionner une option")
        with st.container(horizontal=True):
            with st.container(border=True):
                is_baby = st.selectbox("Est un bébé Pokémon?",options=["Oui","Non"],index=None,help="Sélectionner une option",placeholder="Sélectionner une option")
            with st.container(border=True):
                has_diff = st.selectbox("A des différences de genre?",options=["Oui","Non"],index=None,help="Sélectionner une option",placeholder="Sélectionner une option")
        with st.container(horizontal=True):
            with st.container(border=True,horizontal=True):
                lb_len = st.number_input("Borne inf taille (m)",min_value=self.pokedex["taille_m"].min(),max_value=self.pokedex["taille_m"].max(),value=None,format="%0.1f",help="Entrer une valeur",placeholder="Entrer une valeur")
                ub_len = st.number_input("Borne sup taille (m)",min_value=self.pokedex["taille_m"].min(),max_value=self.pokedex["taille_m"].max(),value=None,format="%0.1f",help="Entrer une valeur",placeholder="Entrer une valeur")
            with st.container(border=True,horizontal=True):
                lb_wei = st.number_input("Borne inf poids (kg)",min_value=self.pokedex["poids_kg"].min(),max_value=self.pokedex["poids_kg"].max(),value=None,format="%0.1f",help="Entrer une valeur",placeholder="Entrer une valeur")
                ub_wei = st.number_input("Borne sup poids (kg)",min_value=self.pokedex["poids_kg"].min(),max_value=self.pokedex["poids_kg"].max(),value=None,format="%0.1f",help="Entrer une valeur",placeholder="Entrer une valeur")
        with st.container(horizontal=True):
            with st.container(border=True,horizontal=True):
                lb_hp = st.number_input("Borne inf PV",min_value=self.pokedex["stat_pv"].min(),max_value=self.pokedex["stat_pv"].max(),value=None,help="Entrer une valeur",placeholder="Entrer une valeur")
                ub_hp = st.number_input("Borne sup PV",min_value=self.pokedex["stat_pv"].min(),max_value=self.pokedex["stat_pv"].max(),value=None,help="Entrer une valeur",placeholder="Entrer une valeur")
            with st.container(border=True,horizontal=True):
                lb_att = st.number_input("Borne inf attaque",min_value=self.pokedex["stat_att"].min(),max_value=self.pokedex["stat_att"].max(),value=None,help="Entrer une valeur",placeholder="Entrer une valeur")
                ub_att = st.number_input("Borne sup attaque",min_value=self.pokedex["stat_att"].min(),max_value=self.pokedex["stat_att"].max(),value=None,help="Entrer une valeur",placeholder="Entrer une valeur")
        with st.container(horizontal=True):
            with st.container(border=True,horizontal=True):
                lb_def = st.number_input("Borne inf défense",min_value=self.pokedex["stat_def"].min(),max_value=self.pokedex["stat_def"].max(),value=None,help="Entrer une valeur",placeholder="Entrer une valeur")
                ub_def = st.number_input("Borne sup défense",min_value=self.pokedex["stat_def"].min(),max_value=self.pokedex["stat_def"].max(),value=None,help="Entrer une valeur",placeholder="Entrer une valeur")
            with st.container(border=True,horizontal=True):
                lb_spe_att = st.number_input("Borne inf att. spé.",min_value=self.pokedex["stat_att_spe"].min(),max_value=self.pokedex["stat_att_spe"].max(),value=None,help="Entrer une valeur",placeholder="Entrer une valeur")
                ub_spe_att = st.number_input("Borne sup att. spé.",min_value=self.pokedex["stat_att_spe"].min(),max_value=self.pokedex["stat_att_spe"].max(),value=None,help="Entrer une valeur",placeholder="Entrer une valeur")
        with st.container(horizontal=True):
            with st.container(border=True,horizontal=True):
                lb_spe_def = st.number_input("Borne inf def. spé.",min_value=self.pokedex["stat_def_spe"].min(),max_value=self.pokedex["stat_def_spe"].max(),value=None,help="Entrer une valeur",placeholder="Entrer une valeur")
                ub_spe_def = st.number_input("Borne sup def. spé.",min_value=self.pokedex["stat_def_spe"].min(),max_value=self.pokedex["stat_def_spe"].max(),value=None,help="Entrer une valeur",placeholder="Entrer une valeur")
            with st.container(border=True,horizontal=True):
                lb_vit = st.number_input("Borne inf vitesse",min_value=self.pokedex["stat_vit"].min(),max_value=self.pokedex["stat_vit"].max(),value=None,help="Entrer une valeur",placeholder="Entrer une valeur")
                ub_vit = st.number_input("Borne sup vitesse",min_value=self.pokedex["stat_vit"].min(),max_value=self.pokedex["stat_vit"].max(),value=None,help="Entrer une valeur",placeholder="Entrer une valeur")
        with st.container(border=True,horizontal=True):
            lb_tot = st.number_input("Borne inf tot. stat.",min_value=self.pokedex["stat_tot"].min(),max_value=self.pokedex["stat_tot"].max(),value=None,help="Entrer une valeur",placeholder="Entrer une valeur")
            ub_tot = st.number_input("Borne sup tot. stat.",min_value=self.pokedex["stat_tot"].min(),max_value=self.pokedex["stat_tot"].max(),value=None,help="Entrer une valeur",placeholder="Entrer une valeur")
        self.parameters = {
            "generation": gen,
            "nom_fr": name_fr.lower(),
            "nom_en": name_en.lower(),
            "type_1": type_1,
            "type_2": type_2,
            "type_exact": exact_type,
            "pre_evolution": has_pre,
            "evolution": has_evo,
            "legendaire": is_legendary,
            "mythique": is_mythical,
            "bebe": is_baby,
            "diff_genres": has_diff,
            "taille_m_bi": lb_len,
            "taille_m_bs": ub_len,
            "poids_kg_bi": lb_wei,
            "poids_kg_bs": ub_wei,
            "stat_pv_bi": lb_hp,
            "stat_pv_bs": ub_hp,
            "stat_att_bi": lb_att,
            "stat_att_bs": ub_att,
            "stat_def_bi": lb_def,
            "stat_def_bs": ub_def,
            "stat_att_spe_bi": lb_spe_att,
            "stat_att_spe_bs": ub_spe_att,
            "stat_def_spe_bi": lb_spe_def,
            "stat_def_spe_bs": ub_spe_def,
            "stat_vit_bi": lb_vit,
            "stat_vit_bs": ub_vit,
            "stat_tot_bi": lb_tot,
            "stat_tot_bs": ub_tot
        }
        if st.button("Rechercher"):
            return True
        else:
            return False

    def results(self):
        """
        Fonction qui affiche les résultats de la recherche. 
        """
        st.subheader("Résultats de la recherche")
        results = self.pokedex.copy()
        query = []
        if self.parameters["generation"] is not None:
            results = results[results.generation==self.parameters["generation"]]
            query.append(f"génération = {self.parameters['generation']}")
        if len(self.parameters["nom_fr"])>0:
            results = results[results.nom_fr_lower.str.contains(self.parameters["nom_fr"])]
            query.append(f"nom (français) contient '{self.parameters['nom_fr']}'")
        if len(self.parameters["nom_en"])>0:
            results = results[results.nom_en_lower.str.contains(self.parameters["nom_en"])]
            query.append(f"nom (anglais) contient '{self.parameters['nom_en']}'")
        if self.parameters["type_1"] is not None:
            if self.parameters["type_2"] is not None:
                if self.parameters["type_exact"]:
                    temp = [self.parameters["type_1"],self.parameters["type_2"]]
                    temp.sort()
                    search_type = "-".join(temp)
                    results = results[results["type_aj"]==search_type]
                    query.append(f"type = {search_type}")
                else:
                    results = results.query(f"type_1=='{self.parameters['type_1']}' or type_2=='{self.parameters['type_1']}' or type_1=='{self.parameters['type_2']}' or type_2=='{self.parameters['type_2']}'")
                    query.append(f"type contient {self.parameters['type_1']}")
                    query.append(f"type contient {self.parameters['type_2']}")
            else:
                if self.parameters["type_exact"]:
                    results = results[(results["type_1"]==self.parameters["type_1"])*results["type_2"].isna()]
                    query.append(f"type = {self.parameters['type_1']}")
                else:
                    results = results.query(f"type_1=='{self.parameters['type_1']}' or type_2=='{self.parameters['type_1']}'")
                    query.append(f"type contient {self.parameters['type_1']}")
        if self.parameters["pre_evolution"]=="Oui":
            results = results[results["pre_evolution"].notna()]
            query.append("a une pré-évolution")
        elif self.parameters["pre_evolution"]=="Non":
            results = results[results["pre_evolution"].isna()]
            query.append("n'a pas de pré-évolution")
        if self.parameters["evolution"]=="Oui":
            results = results[results["evolution"].notna()]
            query.append("a une évolution")
        elif self.parameters["evolution"]=="Non":
            results = results[results["evolution"].isna()]
            query.append("n'a pas d'évolution")
        if self.parameters["legendaire"]=="Oui":
            results = results[results["legendaire"]]
            query.append("est un Pokémon légendaire")
        elif self.parameters["legendaire"]=="Non":
            results = results[~results["legendaire"]]
            query.append("n'est pas un Pokémon légendaire")
        if self.parameters["mythique"]=="Oui":
            results = results[results["mythique"]]
            query.append("est un Pokémon mythique")
        elif self.parameters["mythique"]=="Non":
            results = results[~results["mythique"]]
            query.append("n'est pas un Pokémon mythique")
        if self.parameters["bebe"]=="Oui":
            results = results[results["bebe"]]
            query.append("est un bébé Pokémon")
        elif self.parameters["bebe"]=="Non":
            results = results[~results["bebe"]]
            query.append("n'est pas un bébé Pokémon")
        if self.parameters["diff_genres"]=="Oui":
            results = results[results["diff_genres"]]
            query.append("a des différences de genre")
        elif self.parameters["diff_genres"]=="Non":
            results = results[~results["diff_genres"]]
            query.append("n'a pas de différences de genre")
        if self.parameters["taille_m_bi"] is not None:
            results = results[results["taille_m"]>=self.parameters["taille_m_bi"]]
            query.append(f"taille >= {self.parameters['taille_m_bi']}")
        if self.parameters["taille_m_bs"] is not None:
            results = results[results["taille_m"]<=self.parameters["taille_m_bs"]]
            query.append(f"taille <= {self.parameters['taille_m_bs']}")
        if self.parameters["poids_kg_bi"] is not None:
            results = results[results["poids_kg"]>=self.parameters["poids_kg_bi"]]
            query.append(f"poids >= {self.parameters['poids_kg_bi']}")
        if self.parameters["poids_kg_bs"] is not None:
            results = results[results["poids_kg"]<=self.parameters["poids_kg_bs"]]
            query.append(f"poids <= {self.parameters['poids_kg_bs']}")
        if self.parameters["stat_pv_bi"] is not None:
            results = results[results["stat_pv"]>=self.parameters["stat_pv_bi"]]
            query.append(f"PV >= {self.parameters['stat_pv_bi']}")
        if self.parameters["stat_pv_bs"] is not None:
            results = results[results["stat_pv"]<=self.parameters["stat_pv_bs"]]
            query.append(f"PV <= {self.parameters['stat_pv_bs']}")
        if self.parameters["stat_att_bi"] is not None:
            results = results[results["stat_att"]>=self.parameters["stat_att_bi"]]
            query.append(f"attaque >= {self.parameters['stat_att_bi']}")
        if self.parameters["stat_att_bs"] is not None:
            results = results[results["stat_att"]<=self.parameters["stat_att_bs"]]
            query.append(f"attaque <= {self.parameters['stat_att_bs']}")
        if self.parameters["stat_def_bi"] is not None:
            results = results[results["stat_def"]>=self.parameters["stat_def_bi"]]
            query.append(f"défense >= {self.parameters['stat_def_bi']}")
        if self.parameters["stat_def_bs"] is not None:
            results = results[results["stat_def"]<=self.parameters["stat_def_bs"]]
            query.append(f"défense <= {self.parameters['stat_def_bs']}")
        if self.parameters["stat_att_spe_bi"] is not None:
            results = results[results["stat_att_spe"]>=self.parameters["stat_att_spe_bi"]]
            query.append(f"attaque spéciale >= {self.parameters['stat_att_spe_bi']}")
        if self.parameters["stat_att_spe_bs"] is not None:
            results = results[results["stat_att_spe"]<=self.parameters["stat_att_spe_bs"]]
            query.append(f"attaque spéciale <= {self.parameters['stat_att_spe_bs']}")
        if self.parameters["stat_def_spe_bi"] is not None:
            results = results[results["stat_def_spe"]>=self.parameters["stat_def_spe_bi"]]
            query.append(f"défense spéciale >= {self.parameters['stat_def_spe_bi']}")
        if self.parameters["stat_def_spe_bs"] is not None:
            results = results[results["stat_def_spe"]<=self.parameters["stat_def_spe_bs"]]
            query.append(f"défense spéciale <= {self.parameters['stat_def_spe_bs']}")
        if self.parameters["stat_vit_bi"] is not None:
            results = results[results["stat_vit"]>=self.parameters["stat_vit_bi"]]
            query.append(f"vitesse >= {self.parameters['stat_vit_bi']}")
        if self.parameters["stat_vit_bs"] is not None:
            results = results[results["stat_vit"]<=self.parameters["stat_vit_bs"]]
            query.append(f"vitesse <= {self.parameters['stat_vit_bs']}")
        if self.parameters["stat_tot_bi"] is not None:
            results = results[results["stat_tot"]>=self.parameters["stat_tot_bi"]]
            query.append(f"total stats >= {self.parameters['stat_tot_bi']}")
        if self.parameters["stat_tot_bs"] is not None:
            results = results[results["stat_tot"]<=self.parameters["stat_tot_bs"]]
            query.append(f"total stats <= {self.parameters['stat_tot_bs']}")
        if len(query)>0:
            st.markdown(f"**Requête de recherche** : {' , '.join(query)}")
            if results.shape[0]>0:
                for i in range(min(10,results.shape[0])):
                    with st.container(horizontal=True):
                        st.text(f"#{results.index[i]} {results.iloc[i]['nom_fr']} - {results.iloc[i]['nom_en']}")
                        st.image(results.iloc[i]["sprite"],width=25)
                        st.image(self.types.loc[results.iloc[i]["type_1"],"sprite"],width=25)
                        if results.iloc[i]["type_2"]==results.iloc[i]["type_2"]:
                            st.image(self.types.loc[results.iloc[i]["type_2"],"sprite"],width=25)
                        st.text(f"(génération {results.iloc[i]['generation']})")
                results.index.names = ["#"]
                results.rename(columns={"id": "#", "generation": "Génération", "nom_fr": "Pokémon", "nom_en": "Nom anglais", "type_aj": "Type"},inplace=True)
                if results.shape[0]>10:
                    st.dataframe(results[["Pokémon","Nom anglais","Type","Génération"]].iloc[10:],height="content")
            else:
                st.info("Aucun résultat de recherche")
        else:
            st.error("Aucune requête de recherche")


search = SearchPage()
search.header()

with st.container():
    init = search.settings()

with st.container():
    if init:
        search.results()
    else:
        st.info("La recherche n'est pas lancée.")
