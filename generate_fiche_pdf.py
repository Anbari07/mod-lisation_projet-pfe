from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        self.set_font('helvetica', 'B', 15)
        self.set_text_color(0, 51, 102) # Dark blue
        self.cell(0, 10, "Fiche Synthetique - Projet de Fin d'Etudes", border=False, align='C')
        self.ln(15)

    def section_title(self, title):
        self.set_font('helvetica', 'B', 13)
        self.set_text_color(255, 255, 255)
        self.set_fill_color(0, 102, 204)
        self.cell(0, 8, f"  {title}", border=False, fill=True, align='L', new_x="LMARGIN", new_y="NEXT")
        self.ln(4)

    def body_text(self, text):
        self.set_font('helvetica', '', 11)
        self.set_text_color(0, 0, 0)
        self.multi_cell(0, 6, text)
        self.ln(4)

pdf = PDF()
pdf.add_page()
pdf.set_auto_page_break(auto=True, margin=15)

# --- Titre ---
pdf.set_font('helvetica', 'B', 14)
pdf.set_text_color(0, 0, 0)
pdf.multi_cell(0, 8, "TITRE : L'Economie au Coeur de la Diaspora : Modelisation de l'Impact Macroeconomique sur les Recettes MRE", align='C')
pdf.ln(10)

# --- Resume ---
pdf.section_title("1. RESUME DU PROJET")
pdf.body_text("Ce projet s'inscrit dans le cadre de l'analyse econometrique et de la Data Science appliquee a la finance. Il vise a comprendre, quantifier et predire l'impact des fluctuations macroeconomiques (inflation, marche boursier, marche immobilier) sur le volume des transferts de fonds des Marocains Residant a l'Etranger (MRE). L'aboutissement du projet est la mise en production d'un outil d'aide a la decision interactif permettant d'effectuer des Stress Tests macroeconomiques.")

# --- Problematique ---
pdf.section_title("2. PROBLEMATIQUE")
pdf.body_text("Dans quelle mesure la sante macroeconomique du Maroc dicte-t-elle le comportement financier de sa diaspora ? Comment les phenomenes d'inflation sectorielle (sante, alimentaire) et la valorisation des actifs (bourse, immobilier) influencent-ils la decision d'envoi de devises vers le pays d'origine ?")

# --- Donnees et Variables ---
pdf.section_title("3. EXPLICATION DES DONNEES ET DES VARIABLES")
pdf.body_text("Le projet s'appuie sur une base de donnees temporelle mensuelle (Data Wrangling effectue a partir de donnees brutes heterogenes).")
pdf.set_font('helvetica', 'B', 11)
pdf.cell(0, 6, "Variable Cible (Y) :", new_x="LMARGIN", new_y="NEXT")
pdf.set_font('helvetica', '', 11)
pdf.body_text("- Recettes MRE (en Millions de Dirhams) : Variable desaisonnalisee (via methode additive) pour extraire la tendance de fond et purger les chocs estivaux.")
pdf.set_font('helvetica', 'B', 11)
pdf.cell(0, 6, "Variables Explicatives (X) :", new_x="LMARGIN", new_y="NEXT")
pdf.set_font('helvetica', '', 11)
pdf.body_text("- IPC Alimentaire & IPC Sante : Indices mesurant l'inflation pour tester l'hypothese de la solidarite familiale.\n- Indice MASI : Reflet du marche boursier marocain (effet de richesse).\n- Indice Immobilier : Upsample au niveau mensuel (Forward-Fill) pour evaluer l'effet d'eviction ou d'attractivite de l'investissement dans la pierre.")

# --- Modele ---
pdf.section_title("4. MODELISATION ECONOMETRIQUE")
pdf.body_text("Le noyau analytique repose sur une Regression Lineaire Multiple (OLS - Ordinary Least Squares).")
pdf.body_text("Validation et robustesse :\n- Test de Multicolinearite (VIF) : A revele une forte colinearite entre l'Immobilier et l'IPC Alimentaire.\n- Analyse des Residus : Validation de la normalite des erreurs via Q-Q Plot.\n- Performance : Le modele affiche un coefficient de determination (R2) de 89%, prouvant une forte capacite explicative.")
pdf.body_text("Principales decouvertes :\n- L'Immobilier a un coefficient fortement negatif : une flambee des prix decourage massivement les transferts globaux.\n- Le MASI a un effet positif, suggerant qu'une conjoncture boursiere favorable stimule les investissements MRE.")

# --- Dashboard ---
pdf.section_title("5. DEPLOIEMENT ET DASHBOARD (STREAMLIT)")
pdf.body_text("Pour valoriser ce travail theorique, le modele a ete deploie dans une application Web interactive (Streamlit). Ce Dashboard a destination des decideurs permet de simuler des scenarii de crise (Stress Test). L'utilisateur peut faire varier les indices macroeconomiques de facon dynamique (ex: +15% sur la Sante) et observer instantanement l'impact chiffre sur les recettes MRE, le tout dans une interface simple et intuitive.")

pdf.output(r"c:\PFE\CODE\pfe_mre_project\Fiche_Encadrant_PFE.pdf")
print("PDF encadrant généré.")
