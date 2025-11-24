import streamlit as st
from openai import OpenAI

# 1. Chargement de la clé depuis les secrets
try:
    # On stocke la clé dans une variable qui s'appelle 'ma_cle'
    ma_cle = st.secrets["openai"]["key"]
except Exception:
    st.error("⚠️ Clé introuvable ! Vérifie ton fichier .streamlit/secrets.toml")
    st.stop()

# 2. Connexion
client = OpenAI(api_key=ma_cle)

st.title("🤖 Générateur de Post LinkedIn")

sujet = st.text_input("De quoi veux-tu parler ?")

if st.button("Générer le Post"):
    # ICI : On ne vérifie plus la clé, car si le script arrive ici, c'est qu'elle est bonne.
    if not sujet:
        st.warning("Il faut écrire un sujet !")
    else:
        with st.spinner("Rédaction en cours..."):
            try:
                reponse = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[
                        {"role": "system", "content": "Tu es un expert LinkedIn viral."},
                        {"role": "user", "content": f"Écris un post sur : {sujet}"}
                    ]
                )
                st.success("Post généré avec succès !")
                st.text_area("Ton résultat :", value=reponse.choices[0].message.content, height=300)
            except Exception as e:
                st.error(f"Erreur OpenAI : {e}")