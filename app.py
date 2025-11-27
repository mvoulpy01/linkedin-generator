import streamlit as st
from openai import OpenAI

# Configuration de la page
st.set_page_config(page_title="Agence IA - Générateur", page_icon="⚡")

# 1. Chargement de la clé
try:
    ma_cle = st.secrets["openai"]["key"]
except Exception:
    st.error("⚠️ Clé introuvable ! Vérifie ton fichier secrets.toml")
    st.stop()

client = OpenAI(api_key=ma_cle)

st.title("⚡ Générateur de Contenu - Mode Agence")
st.markdown("---")

# 2. Configuration du Client
col1, col2 = st.columns(2)
with col1:
    client_name = st.text_input("Nom du Client", "Coach Sportif")
with col2:
    tonalite = st.selectbox("Tonalité", ["Inspirant & Storytelling", "Éducatif & Expert", "Clivant & Direct", "Empathique & Doux"])

# 3. Les Sujets (Sépare les idées par des retours à la ligne)
st.subheader("📢 Les Idées de la semaine (1 par ligne)")
sujets_bruts = st.text_area("Colle ici la liste des sujets", height=150, placeholder="Comment vaincre la procrastination\nPourquoi les régimes échouent\nMon histoire personnelle...")

if st.button("🚀 Lancer la production en série"):
    # On transforme le texte en liste (on coupe à chaque ligne)
    liste_sujets = [x for x in sujets_bruts.split("\n") if x.strip()]
    
    if not liste_sujets:
        st.warning("Il faut au moins un sujet !")
    else:
        st.success(f"Démarrage de la production pour {len(liste_sujets)} posts...")
        
        # Barre de chargement
        barre = st.progress(0)
        
        # On prépare des onglets pour afficher les résultats proprement
        tabs = st.tabs([f"Post {i+1}" for i in range(len(liste_sujets))])
        
        # LA BOUCLE MAGIQUE
        for i, sujet in enumerate(liste_sujets):
            with tabs[i]:
                st.subheader(f"Sujet : {sujet}")
                with st.spinner("Rédaction..."):
                    try:
                        prompt_system = f"Tu es un ghostwriter expert pour {client_name}. Ton style est {tonalite}. Fais des phrases courtes. Utilise des sauts de ligne."
                        response = client.chat.completions.create(
                            model="gpt-4o-mini",
                            messages=[
                                {"role": "system", "content": prompt_system},
                                {"role": "user", "content": f"Écris un post LinkedIn complet sur : {sujet}"}
                            ]
                        )
                        contenu = response.choices[0].message.content
                        st.text_area("Résultat (Copier-Coller)", value=contenu, height=400, key=f"post_{i}")
                    except Exception as e:
                        st.error(f"Erreur : {e}")
            
            # Mise à jour de la barre de progression
            barre.progress((i + 1) / len(liste_sujets))
            
        st.balloons()
        st.success("✅ Tous les posts ont été générés !")
