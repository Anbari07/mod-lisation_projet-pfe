import streamlit as st
import pandas as pd
import statsmodels.api as sm
from statsmodels.tsa.seasonal import seasonal_decompose
import plotly.graph_objects as go
import os

# --- Configuration de la page ---
st.set_page_config(page_title="Dashboard MRE Premium", layout="wide", initial_sidebar_state="collapsed")

# --- Charte Graphique ---
PRIMARY_COLOR = "#EE6214"
TEXT_COLOR = "#251310"
BG_COLOR = "#F4F7F6"

st.markdown(f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&display=swap');
    
    /* Cacher le header et footer par defaut de Streamlit pour un look "App" pure */
    #MainMenu {{visibility: hidden;}}
    header {{visibility: hidden;}}
    footer {{visibility: hidden;}}
    .stApp {{
        background: linear-gradient(-45deg, #e0eafc, #cfdef3, #f8f9fa, #e2e8f0);
        background-size: 400% 400%;
        animation: gradientBG 15s ease infinite;
        color: {TEXT_COLOR};
        font-family: 'Outfit', sans-serif;
    }}
    
    @keyframes gradientBG {{
        0% {{ background-position: 0% 50%; }}
        50% {{ background-position: 100% 50%; }}
        100% {{ background-position: 0% 50%; }}
    }}
    
    /* Barre de défilement (Scrollbar) premium */
    ::-webkit-scrollbar {{
        width: 12px;
    }}
    ::-webkit-scrollbar-track {{
        background: rgba(255, 255, 255, 0.5); 
        border-radius: 10px;
    }}
    ::-webkit-scrollbar-thumb {{
        background: {PRIMARY_COLOR}; 
        border-radius: 10px;
        border: 3px solid rgba(255, 255, 255, 0.5);
    }}
    ::-webkit-scrollbar-thumb:hover {{
        background: #d6580f; 
    }}
    
    /* Titre principal avec un effet Gradient (Degrade) */
    .main-title {{
        font-size: 3.5rem;
        font-weight: 800;
        background: -webkit-linear-gradient(45deg, {TEXT_COLOR}, {PRIMARY_COLOR});
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0px;
        text-align: center;
        padding-top: 20px;
    }}
    .sub-title {{
        text-align: center;
        font-size: 1.2rem;
        color: #4a5568;
        margin-bottom: 40px;
        font-weight: 400;
        letter-spacing: 0.5px;
    }}

    /* Tabs styling (Ultra Sleek) */
    div[data-baseweb="tab-list"] {{
        gap: 40px;
        justify-content: center;
        background: rgba(255, 255, 255, 0.4);
        padding: 10px 20px;
        border-radius: 50px;
        backdrop-filter: blur(10px);
        box-shadow: 0 4px 15px rgba(0,0,0,0.05);
        margin-bottom: 30px;
    }}
    div[data-baseweb="tab"] {{
        background-color: transparent !important;
        font-weight: 600;
        font-size: 1.2rem;
        color: #718096;
        transition: all 0.3s ease;
    }}
    div[aria-selected="true"] {{
        color: {PRIMARY_COLOR} !important;
        border-bottom: none !important;
        background: white !important;
        padding: 8px 25px;
        border-radius: 30px;
        box-shadow: 0 4px 10px rgba(238, 98, 20, 0.2);
    }}

    /* Glassmorphism Containers */
    .glass-container {{
        background: rgba(255, 255, 255, 0.6);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid rgba(255, 255, 255, 0.8);
        border-radius: 20px;
        padding: 40px;
        box-shadow: 0 10px 40px 0 rgba(31, 38, 135, 0.08);
    }}
    
    /* Modern KPI Cards */
    .kpi-card {{
        background: white;
        border-radius: 20px;
        padding: 30px;
        box-shadow: 0 10px 25px rgba(0, 0, 0, 0.05);
        text-align: center;
        position: relative;
        overflow: hidden;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        border: 1px solid #edf2f7;
    }}
    .kpi-card::before {{
        content: "";
        position: absolute;
        top: 0; left: 0; right: 0; height: 6px;
        background: linear-gradient(90deg, {PRIMARY_COLOR}, #f6ad55);
    }}
    .kpi-card:hover {{
        transform: translateY(-10px);
        box-shadow: 0 20px 40px rgba(238, 98, 20, 0.15);
    }}
    .kpi-title {{
        font-size: 1.1rem;
        color: #a0aec0;
        font-weight: 600;
        margin-bottom: 15px;
        text-transform: uppercase;
        letter-spacing: 1px;
    }}
    .kpi-value {{
        font-size: 3.2rem;
        font-weight: 800;
        color: {TEXT_COLOR};
        margin: 0;
        line-height: 1.1;
    }}
    .kpi-currency {{
        font-size: 1.5rem;
        color: #cbd5e0;
        font-weight: 400;
    }}
    .kpi-delta {{
        font-size: 1.1rem;
        font-weight: 600;
        margin-top: 15px;
        display: inline-block;
        padding: 6px 16px;
        border-radius: 20px;
    }}
    .delta-pos {{ background: rgba(16, 185, 129, 0.1); color: #10B981; }}
    .delta-neg {{ background: rgba(239, 68, 68, 0.1); color: #EF4444; }}

    /* Result Box styling */
    .result-box {{
        background: white;
        padding: 25px 35px;
        border-radius: 15px;
        border-left: 8px solid {PRIMARY_COLOR};
        margin-top: 40px;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.08);
        font-size: 1.3rem;
        font-weight: 400;
        color: #4a5568;
        animation: slideUp 0.6s cubic-bezier(0.16, 1, 0.3, 1);
        display: flex;
        align-items: center;
        gap: 15px;
    }}
    .result-box strong {{
        color: {TEXT_COLOR};
        font-weight: 800;
    }}
    
    @keyframes slideUp {{
        from {{ opacity: 0; transform: translateY(20px); }}
        to {{ opacity: 1; transform: translateY(0); }}
    }}
    </style>
""", unsafe_allow_html=True)

# --- Logique de Donnees ---
@st.cache_data
def load_data_and_model():
    file_path = os.path.join('data', 'processed', 'dataset_mre_macro.csv')
    df = pd.read_csv(file_path, index_col='Date', parse_dates=True).dropna()
    
    decomposition = seasonal_decompose(df['MRE_MDH'], model='additive', period=12)
    df['Saisonnalite'] = decomposition.seasonal
    df['MRE_Desaisonnalise'] = df['MRE_MDH'] - df['Saisonnalite']
    
    X_vars = ['IPC_Alimentaire', 'IPC_Sante', 'MASI', 'Immo']
    X = sm.add_constant(df[X_vars])
    Y = df['MRE_Desaisonnalise']
    model = sm.OLS(Y, X).fit()
    
    return df, model, X_vars

try:
    df, model, X_vars = load_data_and_model()
except FileNotFoundError:
    st.error("Données introuvables.")
    st.stop()

baseline_values = df[X_vars].iloc[-1]
baseline_mre = df['MRE_MDH'].iloc[-1]

st.markdown("<h1 class='main-title'>L'Économie au Cœur de la Diaspora</h1>", unsafe_allow_html=True)
st.markdown("<div class='sub-title'>Modélisation Macroéconomique & Simulation Interactive des Recettes MRE au Maroc</div>", unsafe_allow_html=True)

tab1, tab2, tab3 = st.tabs(["📖 Présentation", "📊 Analyse Interactive", "🎛️ Simulateur"])

# ----------------- ONGLET 1 : PRESENTATION -----------------
with tab1:
    st.markdown("<div class='glass-container'>", unsafe_allow_html=True)
    try:
        with open('presentation_projet.md', 'r', encoding='utf-8') as f:
            st.markdown(f.read())
    except FileNotFoundError:
        st.markdown("Le fichier de présentation est introuvable.")
    st.markdown("</div>", unsafe_allow_html=True)

# ----------------- ONGLET 2 : GRAPHIQUES -----------------
with tab2:
    st.markdown("<div class='glass-container'>", unsafe_allow_html=True)
    colA, colB = st.columns(2)
    
    with colA:
        st.markdown("<h3 style='color: #EE6214; font-weight: 800;'>📈 Historique vs Prédiction</h3>", unsafe_allow_html=True)
        df['MRE_Predits_complets'] = model.predict(sm.add_constant(df[X_vars])) + df['Saisonnalite']
        
        fig1 = go.Figure()
        fig1.add_trace(go.Scatter(x=df.index, y=df['MRE_MDH'], mode='lines', name='MRE Réel', line=dict(color='#A0AEC0', width=2), fill='tozeroy', fillcolor='rgba(160, 174, 192, 0.1)'))
        fig1.add_trace(go.Scatter(x=df.index, y=df['MRE_Predits_complets'], mode='lines', name='Modèle OLS', line=dict(color=PRIMARY_COLOR, width=3)))
        
        fig1.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            hovermode='x unified',
            margin=dict(l=0, r=0, t=20, b=0),
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
        )
        st.plotly_chart(fig1, use_container_width=True)
        
    with colB:
        st.markdown("<h3 style='color: #EE6214; font-weight: 800;'>🔮 Prévision à 10 ans (Tendance + Saison)</h3>", unsafe_allow_html=True)
        
        import numpy as np
        # 1. Dates futures (120 mois = 10 ans)
        last_date = df.index[-1]
        future_dates = pd.date_range(start=last_date + pd.DateOffset(months=1), periods=120, freq='MS')
        
        # 2. Modélisation de la tendance (Régression linéaire sur le temps)
        time_idx = np.arange(len(df))
        trend_coefs = np.polyfit(time_idx, df['MRE_Desaisonnalise'].bfill(), 1)
        trend_poly = np.poly1d(trend_coefs)
        
        future_time_idx = np.arange(len(df), len(df) + 120)
        future_trend = trend_poly(future_time_idx)
        
        # 3. Ajout de la saisonnalité (Répétition des 12 derniers mois)
        last_12_seasonal = df['Saisonnalite'].iloc[-12:].values
        future_seasonal = np.tile(last_12_seasonal, 10)
        future_mre = future_trend + future_seasonal
        
        # 4. Création du graphique Plotly
        fig2 = go.Figure()
        # On affiche l'historique récent (les 5 dernières années) pour la lisibilité
        fig2.add_trace(go.Scatter(x=df.index[-60:], y=df['MRE_MDH'].iloc[-60:], mode='lines', name='Historique (5 ans)', line=dict(color='#A0AEC0', width=2)))
        # On ajoute la prévision en pointillé
        fig2.add_trace(go.Scatter(x=future_dates, y=future_mre, mode='lines', name='Prévision (10 ans)', line=dict(color='#10B981', width=3, dash='dot')))
        
        fig2.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            hovermode='x unified',
            margin=dict(l=0, r=0, t=20, b=0),
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
            yaxis_title="Recettes MRE (MDH)"
        )
        st.plotly_chart(fig2, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

# ----------------- ONGLET 3 : SIMULATEUR -----------------
with tab3:
    st.markdown("<div class='glass-container'>", unsafe_allow_html=True)
    st.markdown("<h3 style='text-align: center; color: #251310; margin-bottom: 30px; font-weight: 800;'>Ajustez les indicateurs macroéconomiques ci-dessous</h3>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        delta_sante = st.slider("⚕️ Variation de l'IPC Santé", min_value=-20, max_value=20, value=0, format="%d%%")
        delta_alim = st.slider("🛒 Variation de l'IPC Alimentaire", min_value=-20, max_value=20, value=0, format="%d%%")
    
    with col2:
        delta_immo = st.slider("🏠 Variation des Prix de l'Immobilier", min_value=-20, max_value=20, value=0, format="%d%%")
        delta_masi = st.slider("📈 Variation de la Bourse (MASI)", min_value=-20, max_value=20, value=0, format="%d%%")
    
    new_alim = baseline_values['IPC_Alimentaire'] * (1 + delta_alim/100)
    new_sante = baseline_values['IPC_Sante'] * (1 + delta_sante/100)
    new_masi = baseline_values['MASI'] * (1 + delta_masi/100)
    new_immo = baseline_values['Immo'] * (1 + delta_immo/100)
    
    new_X = pd.DataFrame({'const': [1.0], 'IPC_Alimentaire': [new_alim], 'IPC_Sante': [new_sante], 'MASI': [new_masi], 'Immo': [new_immo]})
    baseline_X = pd.DataFrame({'const': [1.0], 'IPC_Alimentaire': [baseline_values['IPC_Alimentaire']], 'IPC_Sante': [baseline_values['IPC_Sante']], 'MASI': [baseline_values['MASI']], 'Immo': [baseline_values['Immo']]})
    
    impact_sur_mre = model.predict(new_X)[0] - model.predict(baseline_X)[0]
    resultat_final = baseline_mre + impact_sur_mre
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    colC, colD = st.columns(2)
    with colC:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Scénario de Base (Aujourd'hui)</div>
            <div class="kpi-value">{int(baseline_mre):,} <span class="kpi-currency">MDH</span></div>
        </div>
        """, unsafe_allow_html=True)
        
    with colD:
        delta_class = "delta-pos" if impact_sur_mre > 0 else "delta-neg" if impact_sur_mre < 0 else ""
        sign = "+" if impact_sur_mre > 0 else ""
        
        st.markdown(f"""
        <div class="kpi-card" style="border-top-color: {'#10B981' if impact_sur_mre > 0 else '#EF4444' if impact_sur_mre < 0 else PRIMARY_COLOR};">
            <div class="kpi-title" style="color: {PRIMARY_COLOR};">Scénario de Stress (Votre Simulation)</div>
            <div class="kpi-value">{int(resultat_final):,} <span class="kpi-currency">MDH</span></div>
            <div class="kpi-delta {delta_class}">{sign}{int(impact_sur_mre):,} MDH ({sign}{(impact_sur_mre/baseline_mre)*100:.1f}%)</div>
        </div>
        """, unsafe_allow_html=True)
    
    if impact_sur_mre > 0:
        message = f"🚀 <strong>Boom attractif !</strong> Vos paramètres stimulent massivement la confiance de la diaspora, générant un gain net de <strong>{int(impact_sur_mre):,} Millions de Dirhams</strong>."
    elif impact_sur_mre < 0:
        message = f"⚠️ <strong>Alerte Fuite de Capitaux :</strong> L'environnement simulé décourage l'envoi de fonds. On prévoit une chute brutale de <strong>{abs(int(impact_sur_mre)):,} Millions de Dirhams</strong>."
    else:
        message = "⚖️ <strong>Point d'Équilibre :</strong> L'impact des variations macroéconomiques s'annule mutuellement."
    
    st.markdown(f"<div class='result-box'>{message}</div>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)
