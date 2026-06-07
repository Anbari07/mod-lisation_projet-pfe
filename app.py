import streamlit as st
import pandas as pd
import statsmodels.api as sm
from statsmodels.tsa.seasonal import seasonal_decompose
import matplotlib.pyplot as plt
import os

# --- Configuration de la page ---
st.set_page_config(page_title="Dashboard MRE", layout="wide")

# --- Charte Graphique ---
PRIMARY_COLOR = "#EE6214"
TEXT_COLOR = "#251310"
BG_COLOR = "#FFFFFF"

st.markdown(f"""
    <style>
    .stApp {{
        background-color: {BG_COLOR};
        color: {TEXT_COLOR};
    }}
    h1, h2, h3, h4, p, label, li {{
        color: {TEXT_COLOR} !important;
    }}
    /* Onglets Streamlit */
    div[data-baseweb="tab-list"] {{
        gap: 24px;
    }}
    div[data-baseweb="tab"] {{
        background-color: transparent !important;
        border-bottom: 2px solid transparent;
    }}
    div[aria-selected="true"] {{
        border-bottom: 2px solid {PRIMARY_COLOR} !important;
        color: {PRIMARY_COLOR} !important;
    }}
    /* Styliser les sliders */
    div[data-baseweb="slider"] div[data-testid="stTickBar"] > div {{
        background-color: {PRIMARY_COLOR} !important;
    }}
    .stSlider > div > div > div > div {{
        background-color: {PRIMARY_COLOR} !important;
    }}
    /* Styliser la boite de resultat */
    .result-box {{
        background-color: #FFF3EB;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid {PRIMARY_COLOR};
        margin-top: 20px;
    }}
    </style>
""", unsafe_allow_html=True)

# --- Logique de Donnees ---
@st.cache_data
def load_data_and_model():
    file_path = os.path.join('data', 'processed', 'dataset_mre_macro.csv')
    df = pd.read_csv(file_path, index_col='Date', parse_dates=True).dropna()
    
    # 1. Desaisonnalisation
    decomposition = seasonal_decompose(df['MRE_MDH'], model='additive', period=12)
    df['Saisonnalite'] = decomposition.seasonal
    df['MRE_Desaisonnalise'] = df['MRE_MDH'] - df['Saisonnalite']
    
    # 2. Entrainement du modele
    X_vars = ['IPC_Alimentaire', 'IPC_Sante', 'MASI', 'Immo']
    X = sm.add_constant(df[X_vars])
    Y = df['MRE_Desaisonnalise']
    model = sm.OLS(Y, X).fit()
    
    return df, model, X_vars

try:
    df, model, X_vars = load_data_and_model()
except FileNotFoundError:
    st.error("Donnees introuvables.")
    st.stop()

# --- Valeurs de reference (Derniere date) ---
baseline_values = df[X_vars].iloc[-1]
baseline_mre = df['MRE_MDH'].iloc[-1]

st.title("🇲🇦 L'Économie au Cœur de la Diaspora")

tab1, tab2, tab3 = st.tabs(["📖 Présentation du Projet", "📊 Analyse Économétrique", "🎛️ Simulateur (Stress Test)"])

# ----------------- ONGLET 1 : PRESENTATION -----------------
with tab1:
    try:
        with open('presentation_projet.md', 'r', encoding='utf-8') as f:
            presentation_text = f.read()
        st.markdown(presentation_text)
    except FileNotFoundError:
        st.markdown("Le fichier de présentation est introuvable.")

# ----------------- ONGLET 2 : GRAPHIQUES -----------------
with tab2:
    st.header("Analyse Visuelle du Modèle")
    colA, colB = st.columns(2)
    
    with colA:
        st.subheader("1. Historique vs Prédiction")
        st.markdown("Comparaison entre les transferts réels et la courbe prédite par notre algorithme.")
        df['MRE_Predits_complets'] = model.predict(sm.add_constant(df[X_vars])) + df['Saisonnalite']
        
        fig1, ax1 = plt.subplots(figsize=(8, 4))
        fig1.patch.set_facecolor(BG_COLOR)
        ax1.set_facecolor(BG_COLOR)
        
        ax1.plot(df.index, df['MRE_MDH'], label='MRE Réel', color=TEXT_COLOR, alpha=0.5, linewidth=1)
        ax1.plot(df.index, df['MRE_Predits_complets'], label='Modèle OLS', color=PRIMARY_COLOR, linewidth=2)
        ax1.legend()
        
        ax1.tick_params(colors=TEXT_COLOR)
        for spine in ax1.spines.values():
            spine.set_edgecolor(TEXT_COLOR)
            
        st.pyplot(fig1)
        
    with colB:
        st.subheader("2. Poids des Variables")
        st.markdown("Impact (positif ou négatif) de chaque indicateur économique sur les transferts MRE.")
        coefs = model.params.drop('const')
        
        fig2, ax2 = plt.subplots(figsize=(8, 4))
        fig2.patch.set_facecolor(BG_COLOR)
        ax2.set_facecolor(BG_COLOR)
        
        colors = [PRIMARY_COLOR if x > 0 else TEXT_COLOR for x in coefs.values]
        bars = ax2.bar(coefs.index, coefs.values, color=colors)
        ax2.axhline(0, color=TEXT_COLOR, linewidth=1)
        
        ax2.tick_params(colors=TEXT_COLOR)
        for spine in ax2.spines.values():
            spine.set_edgecolor(TEXT_COLOR)
            
        st.pyplot(fig2)

# ----------------- ONGLET 3 : SIMULATEUR -----------------
with tab3:
    st.header("Simulateur de Chocs Macroéconomiques")
    st.markdown("Faites glisser les curseurs ci-dessous pour simuler un scénario et voir instantanément son impact sur les envois d'argent.")
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        delta_sante = st.slider("⚕️ Si les prix de la Santé varient de...", min_value=-20, max_value=20, value=0, format="%d%%")
        delta_alim = st.slider("🛒 Si les prix de l'Alimentaire varient de...", min_value=-20, max_value=20, value=0, format="%d%%")
    
    with col2:
        delta_immo = st.slider("🏠 Si les prix de l'Immobilier varient de...", min_value=-20, max_value=20, value=0, format="%d%%")
        delta_masi = st.slider("📈 Si la Bourse (MASI) varie de...", min_value=-20, max_value=20, value=0, format="%d%%")
    
    # Calculs mathématiques
    new_alim = baseline_values['IPC_Alimentaire'] * (1 + delta_alim/100)
    new_sante = baseline_values['IPC_Sante'] * (1 + delta_sante/100)
    new_masi = baseline_values['MASI'] * (1 + delta_masi/100)
    new_immo = baseline_values['Immo'] * (1 + delta_immo/100)
    
    new_X = pd.DataFrame({
        'const': [1.0],
        'IPC_Alimentaire': [new_alim],
        'IPC_Sante': [new_sante],
        'MASI': [new_masi],
        'Immo': [new_immo]
    })
    
    baseline_X = pd.DataFrame({
        'const': [1.0],
        'IPC_Alimentaire': [baseline_values['IPC_Alimentaire']],
        'IPC_Sante': [baseline_values['IPC_Sante']],
        'MASI': [baseline_values['MASI']],
        'Immo': [baseline_values['Immo']]
    })
    
    impact_sur_mre = model.predict(new_X)[0] - model.predict(baseline_X)[0]
    resultat_final = baseline_mre + impact_sur_mre
    
    st.markdown("---")
    
    colC, colD = st.columns(2)
    with colC:
        st.metric(label="Envois Normaux (Aujourd'hui)", value=f"{int(baseline_mre):,} MDH".replace(',', ' '))
    with colD:
        st.metric(label="Envois Simulés (Votre scénario)", value=f"{int(resultat_final):,} MDH".replace(',', ' '), delta=f"{int(impact_sur_mre):,} MDH")
    
    if impact_sur_mre > 0:
        message = f"✅ **Bonne nouvelle !** Votre scénario encourage la diaspora à envoyer **{int(impact_sur_mre):,} MDH de plus** que d'habitude."
    elif impact_sur_mre < 0:
        message = f"⚠️ **Attention :** Votre scénario décourage les envois. La diaspora enverrait **{abs(int(impact_sur_mre)):,} MDH de moins** que d'habitude."
    else:
        message = "➡️ **Aucun impact** : La situation reste stable."
    
    st.markdown(f"<div class='result-box'>{message}</div>", unsafe_allow_html=True)
