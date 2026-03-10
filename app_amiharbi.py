import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta

# Configuration de la page
st.set_page_config(
    page_title="Académie AMIHARBI",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS personnalisé pour un look professionnel "Afrique & Tech"
st.markdown("""
<style>
    .main {
        background-color: #f8f9fa;
    }
    h1 {
        color: #1F3A6B; /* Bleu profond */
    }
    h2 {
        color: #C5973A; /* Or/Ambre */
        border-bottom: 2px solid #1F3A6B;
        padding-bottom: 10px;
    }
    .stButton>button {
        background-color: #1F3A6B;
        color: white;
    }
    .highlight {
        background-color: #fff3cd;
        padding: 15px;
        border-radius: 5px;
        border-left: 5px solid #C5973A;
        margin-bottom: 10px;
    }
    .equation-box {
        background-color: #e9ecef;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
        font-size: 20px;
        font-weight: bold;
        color: #1F3A6B;
    }
</style>
""", unsafe_allow_html=True)

# ============================================================
# BARRE LATÉRALE : NAVIGATION DU COURS
# ============================================================

st.sidebar.title("🎓 Académie AMIHARBI")
st.sidebar.caption("Data Science & Contrôle de Gestion")

modules = [
    "🏠 Introduction & Philosophie",
    "🏛️ Partie I : Transformation du Contrôle",
    "🛠️ Partie II : Outils Data Science (Python/Stats)",
    "📐 Partie III : La Méthode AMIHARBI (Framework)",
    "🔬 Atelier Pratique : Mise en œuvre",
    "🌍 Focus Afrique & Cas Réels"
]

# Initialisation de la session
if 'module' not in st.session_state:
    st.session_state.module = modules[0]

# Menu de navigation
choice = st.sidebar.radio("Parcours Pédagogique", modules, index=modules.index(st.session_state.module))
st.session_state.module = choice

# Barre de progression
progress = (modules.index(choice)) / (len(modules) - 1)
st.sidebar.progress(progress)
st.sidebar.info(f"Progression : {int(progress*100)}%")

# ============================================================
# MODULE 0 : INTRODUCTION
# ============================================================
if choice == modules[0]:
    st.title("SYNERGIE — Data Science & Contrôle de Gestion")
    st.subheader("Le Nouveau Pipeline de la Performance")
    
    st.markdown("### Bienvenue dans le cours interactif basé sur la méthode AMIHARBI")
    
    st.markdown("""
    <div class="highlight">
        <b>Objectif pédagogique</b> : Passer du contrôle de gestion traditionnel (rétrospectif) 
        au contrôle augmenté (prédictif & prescriptif) adapté aux réalités africaines.
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    
    with col1:
        st.info("📚 **Le Paradoxe Africain**\n\nAbondance de données (Mobile Money, ERP) mais pénurie d'intelligence analytique structurée.")
    
    with col2:
        st.success("🎯 **La Promesse**\n\nTransformer les données en décisions éclairées pour créer de la valeur économique.")

    st.markdown("---")
    st.markdown("### L'Équation de la Performance AMIHARBI")
    st.markdown('<div class="equation-box">Performance = Données × Intelligence × Décision</div>', unsafe_allow_html=True)
    
    st.caption("Notez la nature multiplicative : si l'un des facteurs est nul, la performance est nulle.")

# ============================================================
# MODULE 1 : TRANSFORMATION
# ============================================================
elif choice == modules[1]:
    st.title("Partie I : La Transformation du Contrôle de Gestion")
    
    tab1, tab2, tab3 = st.tabs(["📜 Histoire & Limites", "📉 Le Coût de la Latence", "🚀 L'Ère Digitale"])

    with tab1:
        st.subheader("Du Modèle DuPont (1919) à l'IA (2024)")
        st.write("""
        Le contrôle de gestion a évolué de la coordination industrielle (DuPont, Sloan) 
        à la formalisation académique (Anthony, 1965), puis au Balanced Scorecard (1992).
        Aujourd'hui, nous entrons dans l'ère du **Contrôle Augmenté**.
        """)
        
        st.markdown("#### Les 4 Limites Structurelles du Contrôle Classique")
        cols = st.columns(4)
        limits = ["Rétrospection", "Manualité", "Silos", "Subjectivité"]
        icons = ["⏪", "✍️", "🧱", "🧠"]
        for i, col in enumerate(cols):
            col.metric(limits[i], "", delta_color="inverse")
            col.write(icons[i])
            
    with tab2:
        st.subheader("Cas Pratique : Le coût de la latence")
        st.write("Simulation de l'impact d'une variation de cours de matière première.")
        
        col1, col2 = st.columns(2)
        with col1:
            cours_initial = st.slider("Cours initial (FCFA/kg)", 800, 1200, 1000)
            variation = st.slider("Chute du cours (%)", -30, -5, -18)
            volume = st.number_input("Volume en stock (tonnes)", value=500)
        
        with col2:
            latence_jours = st.slider("Latence de détection (jours)", 1, 30, 28)
            
        perte_evitable = (cours_initial * abs(variation)/100 * volume * 1000 * (latence_jours/42))
        
        if latence_jours > 7:
            st.error(f"⚠️ Impact estimé de la latence : {perte_evitable:,.0f} FCFA perdus")
            st.write("Avec un système temps réel (Méthode AMIHARBI), cette perte serait réduite de 85%.")
        else:
            st.success("✅ Détection rapide : Pertes minimisées grâce à l'alerting temps réel.")

    with tab3:
        st.subheader("Les 3 Niveaux du Contrôle Augmenté")
        data_niveaux = {
            'Niveau': ['Descriptif', 'Prédictif', 'Prescriptif'],
            'Question': ['Que s\'est-il passé ?', 'Que va-t-il se passer ?', 'Que faut-il faire ?'],
            'Outils': ['BI, KPIs, Reporting', 'ML, ARIMA, Prophet', 'Optimisation, IA Générative'],
            'Valeur': ['Faible (Base)', 'Élevée', 'Maximale']
        }
        df_niveaux = pd.DataFrame(data_niveaux)
        st.table(df_niveaux)

# ============================================================
# MODULE 2 : OUTILS DATA SCIENCE
# ============================================================
elif choice == modules[2]:
    st.title("Partie II : Les Outils du Contrôleur Augmenté")
    
    tab_py, tab_stats, tab_viz = st.tabs(["🐍 Python pour Finance", "📊 Statistiques Critiques", "📉 Visualisation"])

    with tab_py:
        st.subheader("Python : Le nouveau Excel")
        st.code("""
import pandas as pd

# Ce qui prend 3h sur Excel prend 20 lignes en Python
df = pd.read_csv("grand_livre.csv")
df["marge"] = df["ca"] - df["cout"]
analyse = df.groupby("filiale")["marge"].sum()
        """, language='python')
        
        st.markdown("#### Feature Engineering pour le Contrôle de Gestion")
        st.write("Création d'indicateurs avancés (Marge Brute %, EBITDA, Croissance YoY) automatisés.")
        
        # Simulateur ABC
        st.markdown("---")
        st.markdown("### Démonstration : Analyse ABC des Clients (Pareto)")
        
        # Génération de données fictives
        np.random.seed(42)
        n_clients = 100
        ca_clients = np.random.exponential(scale=50000, size=n_clients) * 10
        df_abc = pd.DataFrame({'Client': [f'C-{i}' for i in range(n_clients)], 'CA': ca_clients})
        df_abc = df_abc.sort_values('CA', ascending=False).reset_index(drop=True)
        df_abc['CA_Cumule'] = df_abc['CA'].cumsum()
        df_abc['Pct_Cumule'] = df_abc['CA_Cumule'] / df_abc['CA'].sum() * 100
        
        fig = px.line(df_abc, x=df_abc.index, y='Pct_Cumule', title="Courbe de Pareto (Clients)")
        fig.add_hline(y=80, line_dash="dash", line_color="red", annotation_text="80% du CA")
        st.plotly_chart(fig, use_container_width=True)

    with tab_stats:
        st.subheader("Corrélation vs Causalité")
        st.warning("Attention aux décisions hâtives ! Une corrélation ne signifie pas un lien de cause à effet.")
        
        st.markdown("#### Détection des Outliers (Méthode IQR)")
        st.write("Détection automatique des anomalies dans les coûts ou ventes.")
        
        # Simulateur Outliers
        data_couts = np.random.normal(100, 15, 100)
        data_couts = np.append(data_couts, [300, 320, 5]) # Ajout d'outliers
        
        fig2 = px.box(y=data_couts, title="Distribution des Coûts avec Outliers")
        st.plotly_chart(fig2, use_container_width=True)
        st.info("Les points au-dessus de la moustache supérieure sont des outliers à investiguer.")

    with tab_viz:
        st.subheader("Visualisation Efficace")
        st.write("Principe de Tufte : Maximiser le ratio Données/Encre.")
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("**✅ À utiliser**")
            st.write("- Courbes pour l'évolution temporelle")
            st.write("- Barres pour la comparaison")
            st.write("- Nuage de points pour les corrélations")
        with col2:
            st.markdown("**❌ À éviter**")
            st.write("- Camemberts pour >4 catégories")
            st.write("- Graphiques 3D")
            st.write("- Échelles tronquées")

# ============================================================
# MODULE 3 : LA MÉTHODE AMIHARBI
# ============================================================
elif choice == modules[3]:
    st.title("Partie III : La Méthode AMIHARBI")
    st.markdown("### Architecture Complète pour la Performance")
    
    st.image("https://via.placeholder.com/800x200/1F3A6B/FFFFFF?text=Framework+AMIHARBI:+8+Etapes", use_column_width=True)

    # Définition des étapes
    etapes = {
        "A - Acquisition": "Cartographie des sources (ERP, CRM, Mobile Money, IoT). Audit qualité.",
        "M - Modélisation": "Feature Engineering. Création de variables métier (Marge, Churn Risk).",
        "I - Intelligence": "Analyse Exploratoire (EDA). Tests d'hypothèses managériales.",
        "H - Hybridation": "Interface Humain-IA. Validation des intuitions par la donnée.",
        "A - Analyse Prédictive": "Modèles ML (Prophet, Gradient Boosting). Forecasting.",
        "R - Recommandations": "Génération de préconisations actionnables (Prescriptif).",
        "B - Business Decision": "Support à la décision. Tableaux de bord exécutifs.",
        "I - Impact Économique": "Mesure du ROI analytique. Calcul de valeur créée."
    }

    selected = st.selectbox("Sélectionnez une étape du pipeline", list(etapes.keys()))
    st.info(f"**{selected}** : {etapes[selected]}")

    st.markdown("---")
    st.subheader("Simulateur de Maturité")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        d = st.slider("Qualité Données (D)", 0, 100, 70)
    with col2:
        i = st.slider("Intelligence Analytique (I)", 0, 100, 60)
    with col3:
        dec = st.slider("Culture Décisionnelle (D)", 0, 100, 50)
        
    score = (d/100) * (i/100) * (dec/100) * 100 # Formule simplifiée
    st.metric("Score de Synergie AMIHARBI", f"{score:.1f} / 100")
    if score < 30: st.error("Niveau 1 : Risque élevé. Manque de fiabilité.")
    elif score < 60: st.warning("Niveau 2 : Potentiel inexploité.")
    else: st.success("Niveau 3 : Excellence opérationnelle.")

# ============================================================
# MODULE 4 : ATELIER PRATIQUE
# ============================================================
elif choice == modules[4]:
    st.title("🔬 Atelier Pratique : Mise en œuvre")
    st.markdown("Appliquez les concepts dans un contexte simulé.")

    st.subheader("Cas : Prévision des Ventes (Étape A & A)")
    
    # Génération de données temporelles
    dates = pd.date_range(start="2023-01-01", periods=12, freq='M')
    sales = [120, 135, 150, 145, 160, 200, 220, 210, 190, 180, 230, 250] + np.random.randint(-10, 10, 12)
    df_ventes = pd.DataFrame({'Date': dates, 'Ventes_Réelles': sales})
    
    # Simuler une prévision simple
    last_avg = np.mean(sales[-3:])
    df_ventes['Prévision_Lissage'] = df_ventes['Ventes_Réelles'].rolling(3).mean().shift(1)
    
    # Visualisation
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df_ventes['Date'], y=df_ventes['Ventes_Réelles'], 
                             mode='lines+markers', name='Réel'))
    fig.add_trace(go.Scatter(x=df_ventes['Date'], y=df_ventes['Prévision_Lissage'], 
                             mode='lines', name='Prévision', line=dict(dash='dash')))
    
    fig.update_layout(title="Analyse Prédictive - Ventes Mensuelles", template="plotly_white")
    st.plotly_chart(fig, use_column_width=True)
    
    # Calcul MAPE
    mape = np.mean(np.abs((df_ventes['Ventes_Réelles'] - df_ventes['Prévision_Lissage']) / df_ventes['Ventes_Réelles'])) * 100
    col1, col2 = st.columns(2)
    col1.metric("MAPE (Erreur moyenne)", f"{mape:.1f}%")
    if mape < 10: col2.success("Excellente précision")
    else: col2.warning("Précision à améliorer")
    
    st.code("""
# Extrait du Pipeline AMIHARBI
from prophet import Prophet
# 1. Acquisition (A) : chargement
# 2. Modélisation (M) : feature engineering
# 3. Analyse (A) : Entraînement Prophet
# 4. Recommandation (R) : Ajustement budget
    """, language='python')

# ============================================================
# MODULE 5 : FOCUS AFRIQUE
# ============================================================
elif choice == modules[5]:
    st.title("🌍 Focus Afrique & Cas Réels")
    
    st.markdown("""
    L'Afrique présente des défis uniques mais aussi des opportunités immenses 
    (Mobile Money, Croissance démographique).
    """)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Défis Spécifiques")
        st.write("- **Infrastructure** : Coupures électriques,Connectivité")
        st.write("- **Informel** : 55-85% de l'économie hors SI formel")
        st.write("- **Qualité Data** : Données disparates, silotées")
        
    with col2:
        st.subheader("Opportunités Analytiques")
        st.write("- **Mobile Money** : Données financières massives (M-Pesa, Orange)")
        st.write("- **Leapfrogging** : Passage direct au Cloud & Mobile")
        st.write("- **Coûts** : Déploiement analytics plus rapide qu'en Occident")
        
    st.markdown("---")
    
    # Carte fictive des performances
    st.subheader("Benchmark Sectoriel Africain")
    
    data_secteurs = pd.DataFrame({
        'Secteur': ['Banque', 'Télécoms', 'Agroalimentaire', 'Retail', 'Énergie'],
        'Maturité Data': [75, 90, 45, 50, 60],
        'ROI Potentiel': [30, 40, 20, 15, 25]
    })
    
    fig = px.scatter(data_secteurs, x='Maturité Data', y='ROI Potentiel', 
                     size='ROI Potentiel', color='Secteur', hover_name='Secteur',
                     title="Potentiel de la Méthode AMIHARBI par Secteur",
                     size_max=60)
    st.plotly_chart(fig, use_column_width=True)
    
    with st.expander("📖 Étude de Cas : Transformation à Ecobank"):
        st.write("""
        **Problème** : 35 pays, systèmes hétérogènes, reporting long.
        
        **Solution AMIHARBI** :
        - Unified Data Lake
        - Scoring Crédit ML
        - Tableaux de bord temps réel
        
        **Résultats** :
        - Délai reporting : 8j → 4h
        - Pertes sur crédits : -12%
        """)

# ============================================================
# FOOTER
# ============================================================
st.markdown("---")
st.markdown("""
<div style="text-align: center; opacity: 0.7;">
    <small>© 2024 Cours Interactif basé sur "SYNERGIE" d'Ami Arbi.<br>
    Projet pédagogique - Tous droits réservés à l'auteur original.</small>
</div>
""", unsafe_allow_html=True)