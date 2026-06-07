from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        self.set_font('helvetica', 'B', 15)
        self.cell(0, 10, "Plan Provisoire du Projet de Fin d'Etudes (PFE)", border=False, align='C')
        self.ln(15)

    def chapter_title(self, title):
        self.set_font('helvetica', 'B', 14)
        self.set_fill_color(230, 230, 230)
        self.cell(0, 10, title, border=True, fill=True, align='L')
        self.ln(12)

    def chapter_body(self, text):
        self.set_font('helvetica', '', 12)
        self.multi_cell(0, 8, text)
        self.ln(5)

pdf = PDF()
pdf.add_page()
pdf.set_auto_page_break(auto=True, margin=15)

# --- Content ---
part1_title = "PARTIE 1 : CADRE THEORIQUE ET INSTITUTIONNEL"
part1_body = """Chapitre 1 : Les Marocains Residant a l'Etranger (MRE) : Enjeux historiques et economiques
1.1. Histoire et evolution de l'emigration marocaine.
1.2. Le role socio-economique vital des transferts MRE pour le Maroc.
1.3. Les nouveaux defis et attentes de la diaspora (investissement, immobilier, inflation).

Chapitre 2 : La Banque Populaire et l'accompagnement des MRE
2.1. Presentation du Groupe Banque Centrale Populaire (GBCP).
2.2. Le role historique de la Banque Populaire dans l'inclusion financiere des MRE.
2.3. Le service MDM (Marocains Du Monde) : Strategie, offres dediees et positionnement sur le marche.
"""

part2_title = "PARTIE 2 : CADRE PRATIQUE - MODELISATION DES RECETTES MRE"
part2_body = """Chapitre 3 : Approche methodologique et Ingenierie des donnees
3.1. Problematique de recherche : Impact de la macroeconomie sur les recettes MRE.
3.2. Collecte et preparation des donnees (Data Wrangling, Upsampling de l'immobilier).
3.3. Analyse statistique exploratoire (Statistiques descriptives, saisonnalite, asymetrie).

Chapitre 4 : Modelisation Econometrique et Deploiement Technologique
4.1. Construction du modele de Regression Multiple (OLS) et gestion de la multicolinearite (Test VIF).
4.2. Interpretation des resultats : Effet d'eviction de l'immobilier, impact du MASI et role de l'inflation.
4.3. Deploiement en production : Developpement d'un simulateur de « Stress Test » interactif via Streamlit.
"""

# Write
pdf.set_font('helvetica', 'B', 13)
pdf.multi_cell(0, 8, "Theme : L'Economie au Service de la Diaspora : Modelisation de l'Impact Macroeconomique sur les Recettes MRE", align='C')
pdf.ln(15)

pdf.set_font('helvetica', 'B', 12)
pdf.cell(0, 10, "Introduction Generale", ln=True)
pdf.ln(5)

pdf.chapter_title(part1_title)
pdf.chapter_body(part1_body)

pdf.chapter_title(part2_title)
pdf.chapter_body(part2_body)

pdf.set_font('helvetica', 'B', 12)
pdf.cell(0, 10, "Conclusion Generale", ln=True)
pdf.cell(0, 10, "Bibliographie et Webographie", ln=True)
pdf.cell(0, 10, "Annexes", ln=True)

pdf.output(r"c:\PFE\CODE\pfe_mre_project\Plan_PFE_Provisoire.pdf")
print("PDF genere avec succes.")
