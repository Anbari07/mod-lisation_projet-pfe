import pandas as pd
import numpy as np
import os

data_dir = r"c:\PFE\CODE\pfe_mre_project\data\raw"
processed_dir = r"c:\PFE\CODE\pfe_mre_project\data\processed"

print("--- 1. Processing MRE ---")
df_mre_raw = pd.read_excel(os.path.join(data_dir, 'Evol_MRE_Mensuel_5 (1).XLSX'), skiprows=2)
cols = df_mre_raw.columns.tolist()
df_mre = df_mre_raw.rename(columns={cols[1]: 'Annee'})
df_mre = df_mre.dropna(subset=['Annee'])
month_cols = cols[2:14]
df_mre = df_mre[['Annee'] + month_cols].copy()
df_mre_melted = df_mre.melt(id_vars=['Annee'], var_name='Mois_Nom', value_name='MRE_MDH')
month_map = {col: str(i).zfill(2) for i, col in enumerate(month_cols, 1)}
df_mre_melted['Mois'] = df_mre_melted['Mois_Nom'].map(month_map)
df_mre_melted = df_mre_melted.dropna(subset=['Mois'])
df_mre_melted['Annee'] = df_mre_melted['Annee'].astype(str).str.extract(r'(\d{4})')[0]
df_mre_melted = df_mre_melted.dropna(subset=['Annee', 'MRE_MDH'])
df_mre_melted['Date'] = pd.to_datetime(df_mre_melted['Annee'] + '-' + df_mre_melted['Mois'])
df_mre_clean = df_mre_melted[['Date', 'MRE_MDH']].sort_values('Date').set_index('Date')

print("--- 2. Processing IPC Alimentaire ---")
try:
    df_ipc_alim_raw = pd.read_csv(os.path.join(data_dir, 'ipc alimentaire.xls'), sep=',')
    if len(df_ipc_alim_raw.columns) < 5:
        df_ipc_alim_raw = pd.read_csv(os.path.join(data_dir, 'ipc alimentaire.xls'), sep=';')
except:
    df_ipc_alim_raw = pd.read_excel(os.path.join(data_dir, 'ipc alimentaire.xls'))

cols_alim = df_ipc_alim_raw.columns
year_col = [c for c in cols_alim if 'ann' in c.lower() and 'code' not in c.lower()][0]
month_col = [c for c in cols_alim if 'mois' in c.lower() and 'code' in c.lower()][0] 
val_col = 'Valeur'
df_ipc_alim = df_ipc_alim_raw[[year_col, month_col, val_col]].copy()
df_ipc_alim = df_ipc_alim.dropna()
df_ipc_alim['Mois_num'] = df_ipc_alim[month_col].astype(int) - 7000
df_ipc_alim['Date'] = pd.to_datetime(df_ipc_alim[year_col].astype(int).astype(str) + '-' + df_ipc_alim['Mois_num'].astype(str).str.zfill(2))
df_ipc_alim_clean = df_ipc_alim[['Date', val_col]].rename(columns={val_col: 'IPC_Alimentaire'}).sort_values('Date').set_index('Date')

print("--- 3. Processing IPC Sante ---")
df_ipc_sante_raw = pd.read_csv(os.path.join(data_dir, 'ipc sante.csv'))
df_ipc_sante_raw['Date'] = pd.to_datetime(df_ipc_sante_raw['TIME_PERIOD'].str.replace('-M', '-'))
df_ipc_sante_clean = df_ipc_sante_raw[['Date', 'OBS_VALUE']].rename(columns={'OBS_VALUE': 'IPC_Sante'}).sort_values('Date').set_index('Date')

print("--- 4. Processing MASI ---")
df_masi_raw = pd.read_csv(os.path.join(data_dir, 'masi, 2007-2025.csv'))
df_masi_raw['Date'] = pd.to_datetime(df_masi_raw['Date'], format='%d/%m/%Y')
df_masi_raw['MASI'] = df_masi_raw['Dernier'].astype(str).str.replace('.', '').str.replace(',', '.').astype(float)
df_masi_clean = df_masi_raw[['Date', 'MASI']].sort_values('Date').set_index('Date')
df_masi_clean.index = df_masi_clean.index.to_period('M').to_timestamp()

print("--- 5. Processing Real Estate ---")
df_re_raw = pd.read_excel(os.path.join(data_dir, 'real estate.xlsx'), sheet_name='Quarterly')
df_re_clean = df_re_raw.rename(columns={'observation_date': 'Date', 'QMAR628BIS': 'Immo'}).set_index('Date')
# Upsampling de trimestriel à mensuel (Forward Fill)
df_re_monthly = df_re_clean.resample('MS').ffill()

print("--- 6. Merging All ---")
df_merged = pd.concat([df_mre_clean, df_ipc_alim_clean, df_ipc_sante_clean, df_masi_clean, df_re_monthly], axis=1, join='inner')
print("Final shape:", df_merged.shape)

output_path = os.path.join(processed_dir, 'dataset_mre_macro.csv')
df_merged.to_csv(output_path)
print(f"Saved to {output_path}")
