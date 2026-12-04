"""
build_explanation_pdfs_m3.py
============================
NETW504 Random Signals and Noise - Milestone 3 (PCA)
Team Name: Hloz

Generates 3 comprehensive explanation PDFs for Milestone 3 (connected with M2):
1. Hloz_M3_Code_Explanation.pdf
2. Hloz_M3_Project_and_Report_Walkthrough.pdf
3. Hloz_M3_Evaluation_Questions_and_Answers.pdf
"""

import os
import json
import shutil
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, HRFlowable
)
from reportlab.pdfgen import canvas

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
M3_SUBMIT_DIR = os.path.join(BASE_DIR, "..", "m3 submit")
JSON_PATH = os.path.join(BASE_DIR, "summary_data_m3.json")

with open(JSON_PATH, "r") as f:
    summary_m3 = json.load(f)

class NumberedCanvasBuilder:
    def __init__(self, doc_title):
        self.doc_title = doc_title

    def __call__(self, *args, **kwargs):
        title = self.doc_title
        class DynamicNumberedCanvas(canvas.Canvas):
            def __init__(self, *c_args, **c_kwargs):
                super().__init__(*c_args, **c_kwargs)
                self._saved_page_states = []

            def showPage(self):
                self._saved_page_states.append(dict(self.__dict__))
                self._startPage()

            def save(self):
                num_pages = len(self._saved_page_states)
                for state in self._saved_page_states:
                    self.__dict__.update(state)
                    self.draw_page_decorations(num_pages)
                    super().showPage()
                super().save()

            def draw_page_decorations(self, page_count):
                self.saveState()
                self.setFont("Helvetica", 8)
                self.setFillColor(colors.HexColor("#555555"))
                if self._pageNumber > 1:
                    self.drawString(54, letter[1] - 36, f"NETW504 Random Signals & Noise — {title} | Team Hloz")
                    self.setStrokeColor(colors.HexColor("#dddddd"))
                    self.setLineWidth(0.5)
                    self.line(54, letter[1] - 42, letter[0] - 54, letter[1] - 42)
                self.drawRightString(letter[0] - 54, 30, f"Page {self._pageNumber} of {page_count}")
                self.drawString(54, 30, "Team Hloz — NETW504 Fall 2026 — Prof. Talal Elshabrawy")
                self.setStrokeColor(colors.HexColor("#dddddd"))
                self.setLineWidth(0.5)
                self.line(54, 42, letter[0] - 54, 42)
                self.restoreState()
        return DynamicNumberedCanvas(*args, **kwargs)

def get_custom_styles():
    styles = getSampleStyleSheet()
    return {
        'title': ParagraphStyle('DocTitle', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=17.5, leading=21, textColor=colors.HexColor("#1a365d"), spaceAfter=4),
        'subtitle': ParagraphStyle('DocSubTitle', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=10.5, leading=13, textColor=colors.HexColor("#2b6cb0"), spaceAfter=5),
        'meta': ParagraphStyle('DocMeta', parent=styles['Normal'], fontName='Helvetica', fontSize=8.5, leading=12, textColor=colors.HexColor("#333333"), spaceAfter=8),
        'h1': ParagraphStyle('H1_Custom', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=11.5, leading=14.5, textColor=colors.HexColor("#1a365d"), spaceBefore=9, spaceAfter=4, keepWithNext=True),
        'h2': ParagraphStyle('H2_Custom', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=9.8, leading=12.5, textColor=colors.HexColor("#2b6cb0"), spaceBefore=7, spaceAfter=3, keepWithNext=True),
        'body': ParagraphStyle('Body_Custom', parent=styles['Normal'], fontName='Helvetica', fontSize=8.5, leading=11.5, textColor=colors.HexColor("#222222"), spaceAfter=5),
        'code_box': ParagraphStyle('CodeBox', parent=styles['Normal'], fontName='Courier', fontSize=7.4, leading=9.5, textColor=colors.HexColor("#1e293b"), backColor=colors.HexColor("#f8fafc"), borderColor=colors.HexColor("#cbd5e1"), borderWidth=0.5, borderPadding=6, spaceAfter=6),
        'callout': ParagraphStyle('CalloutBox', parent=styles['Normal'], fontName='Helvetica', fontSize=8, leading=11, textColor=colors.HexColor("#1e3a8a"), backColor=colors.HexColor("#eff6ff"), borderColor=colors.HexColor("#93c5fd"), borderWidth=0.8, borderPadding=6, spaceAfter=6),
        'question': ParagraphStyle('Question_Style', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=9.3, leading=12.2, textColor=colors.HexColor("#1a365d"), spaceBefore=8, spaceAfter=2, keepWithNext=True),
        'answer': ParagraphStyle('Answer_Style', parent=styles['Normal'], fontName='Helvetica', fontSize=8.4, leading=11.3, textColor=colors.HexColor("#1e293b"), spaceAfter=6),
        'table_cell': ParagraphStyle('TableCell', parent=styles['Normal'], fontName='Helvetica', fontSize=7.4, leading=9.4, textColor=colors.HexColor("#222222")),
        'table_header': ParagraphStyle('TableHeader', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=7.4, leading=9.4, textColor=colors.white, alignment=1)
    }

def make_header_banner(title_text, subtitle_text, styles):
    story = []
    story.append(Paragraph("NETW504: Random Signals and Noise — GUC Fall 2026", styles['subtitle']))
    story.append(Paragraph(title_text, styles['title']))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor("#1a365d"), spaceBefore=2, spaceAfter=6))
    meta_text = f"""
    <b>Instructor:</b> Prof. Talal Elshabrawy &nbsp;|&nbsp; <b>Team Name:</b> Hloz<br/>
    <b>Team Members:</b> Mazen Mohamed Hamdy Altelbany (64-12371), Malak Sherif Mohamed (64-10784), Suhad Eyhab Rasheed (64-31506), Sama Ismael Ahel (64-19880)<br/>
    <b>Topic:</b> {subtitle_text}
    """
    story.append(Paragraph(meta_text, styles['meta']))
    return story

# ==============================================================================
# PDF 1: MILESTONE 3 CODE BLOCKS EXPLANATION
# ==============================================================================
def generate_code_explanation_pdf(output_path):
    doc = SimpleDocTemplate(output_path, pagesize=letter, leftMargin=54, rightMargin=54, topMargin=54, bottomMargin=54)
    styles = get_custom_styles()
    story = make_header_banner(
        "Milestone 3: Code Blocks Explanation Guide",
        "Cell-by-Cell Walkthrough of PCA &amp; Classifier Retraining (`Hloz_M3.ipynb` Cells 17–21)",
        styles
    )

    story.append(Paragraph("1. Connection to Milestone 2", styles['h1']))
    story.append(Paragraph(
        "Milestone 3 is appended directly to the end of Milestone 2 inside <code>Hloz_M3.ipynb</code>. It reuses the exact variables "
        "computed in Cells 1–16: <code>X_train</code> (7,000 &times; 11), <code>X_val</code> (1,500 &times; 11), <code>X_test</code> (1,500 &times; 11), "
        "<code>y_train</code>, <code>y_val</code>, <code>y_test</code>, as well as the Milestone 2 test predictions (<code>gnb_test_predictions</code> "
        "and <code>dt_test_predictions</code>).",
        styles['body']
    ))

    story.append(Paragraph("Cell 17: Fitting 2-Component and 3-Component PCA on Training Features Only", styles['h2']))
    story.append(Paragraph(
        "<b>Purpose:</b> Performs unsupervised dimensionality reduction from 11 standardized features down to 2 and 3 orthogonal principal components.",
        styles['body']
    ))
    story.append(Paragraph(
        "from sklearn.decomposition import PCA<br/>"
        "pca_2 = PCA(n_components=2, random_state=42)<br/>"
        "pca_3 = PCA(n_components=3, random_state=42)<br/>"
        "# Fit strictly on standardized training features (NO target labels, NO val/test)<br/>"
        "pca_2.fit(X_train)<br/>"
        "pca_3.fit(X_train)<br/>"
        "# Project all three splits into the learned principal subspaces<br/>"
        "X_train_pca2, X_val_pca2, X_test_pca2 = pca_2.transform(X_train), pca_2.transform(X_val), pca_2.transform(X_test)<br/>"
        "X_train_pca3, X_val_pca3, X_test_pca3 = pca_3.transform(X_train), pca_3.transform(X_val), pca_3.transform(X_test)",
        styles['code_box']
    ))
    story.append(Paragraph(
        "<b>Why fit on X_train only?</b> PCA computes the sample covariance matrix and its eigenvectors. Fitting on validation or test data "
        "would leak test variance structure into the projection axes. Keeping <code>y_train</code> outside PCA ensures strictly unsupervised projection.",
        styles['callout']
    ))

    story.append(Paragraph("Cell 18: 2D Scatter Plot of PC1 vs PC2", styles['h2']))
    story.append(Paragraph(
        "<b>Purpose:</b> Plots the 1,500 untouched test samples in 2D space (PC1 on x-axis, PC2 on y-axis), colored by actual class "
        "(<code>0 = Stayed</code> in blue, <code>1 = Churned</code> in orange).",
        styles['body']
    ))
    story.append(Paragraph(
        "mask_0 = (y_test.values == 0); mask_1 = (y_test.values == 1)<br/>"
        "ax.scatter(X_test_pca2[mask_0, 0], X_test_pca2[mask_0, 1], c='#2b6cb0', label='Stayed (0)', alpha=0.55)<br/>"
        "ax.scatter(X_test_pca2[mask_1, 0], X_test_pca2[mask_1, 1], c='#dd6b20', label='Churned (1)', alpha=0.75)",
        styles['code_box']
    ))

    story.append(Paragraph("Cell 19: Interactive Rotatable 3D Scatter Plot (Plotly)", styles['h2']))
    story.append(Paragraph(
        "<b>Purpose:</b> Uses <code>plotly.express.scatter_3d</code> to render an interactive, rotatable 3D scatter plot of PC1, PC2, and PC3 "
        "for the exact same 1,500 test records.",
        styles['body']
    ))
    story.append(Paragraph(
        "import plotly.express as px<br/>"
        "df_pca3_plot = pd.DataFrame({'PC1': X_test_pca3[:, 0], 'PC2': X_test_pca3[:, 1], 'PC3': X_test_pca3[:, 2],<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;'Actual Class': ['Churned (1)' if c == 1 else 'Stayed (0)' for c in y_test.values]})<br/>"
        "fig_3d = px.scatter_3d(df_pca3_plot, x='PC1', y='PC2', z='PC3', color='Actual Class',<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;color_discrete_map={'Stayed (0)': '#2b6cb0', 'Churned (1)': '#dd6b20'}, opacity=0.65)<br/>"
        "fig_3d.show()",
        styles['code_box']
    ))

    story.append(Paragraph("Cell 20 &amp; 21: Retraining Classifiers &amp; M2 vs M3 Comparison", styles['h2']))
    story.append(Paragraph(
        "<b>Purpose:</b> Retrains <code>GaussianNB</code> and <code>DecisionTreeClassifier(max_depth=8, min_samples_split=20, min_samples_leaf=10)</code> "
        "on both <code>X_train_pca2</code> and <code>X_train_pca3</code>, then benchmarks Accuracy, Macro Precision, Macro Recall, Macro F1, and Class F1 "
        "against Milestone 2 (No PCA) on the untouched test set.",
        styles['body']
    ))
    story.append(Paragraph(
        "gnb_pca2 = GaussianNB().fit(X_train_pca2, y_train)<br/>"
        "dt_pca2  = DecisionTreeClassifier(max_depth=8, min_samples_split=20, min_samples_leaf=10, random_state=42).fit(X_train_pca2, y_train)<br/>"
        "gnb_pca3 = GaussianNB().fit(X_train_pca3, y_train)<br/>"
        "dt_pca3  = DecisionTreeClassifier(max_depth=8, min_samples_split=20, min_samples_leaf=10, random_state=42).fit(X_train_pca3, y_train)",
        styles['code_box']
    ))

    doc.build(story, canvasmaker=NumberedCanvasBuilder("Milestone 3 Code Explanation"))

# ==============================================================================
# PDF 2: MILESTONE 3 & REPORT WALKTHROUGH
# ==============================================================================
def generate_project_and_report_pdf(output_path):
    doc = SimpleDocTemplate(output_path, pagesize=letter, leftMargin=54, rightMargin=54, topMargin=54, bottomMargin=54)
    styles = get_custom_styles()
    story = make_header_banner(
        "Milestone 3: Project &amp; Report Walkthrough",
        "How Milestone 2 &amp; 3 Connect, PCA Theory, and Page-by-Page Breakdown of `Hloz_M3_Report.pdf`",
        styles
    )

    story.append(Paragraph("1. How Milestone 2 and Milestone 3 Connect", styles['h1']))
    story.append(Paragraph(
        "In <b>Milestone 2</b>, we trained classifiers on all 11 standardized features and observed that <b>Decision Tree (depth=8)</b> achieved "
        "the best performance (Accuracy = 86.73%, Macro F1 = 0.7696), while <b>GaussianNB</b> achieved 82.47% Accuracy and 0.6722 Macro F1.<br/>"
        "In <b>Milestone 3</b>, we test whether <b>Principal Component Analysis (PCA)</b>—an orthogonal linear projection that maximizes retained variance—can "
        "compress those 11 features into 2 or 3 principal components while preserving classification accuracy.",
        styles['body']
    ))

    story.append(Paragraph("2. Page-by-Page Breakdown of `Hloz_M3_Report.pdf` (2 Pages Max)", styles['h1']))
    story.append(Paragraph(
        "<b>Page 1: PCA Setup, Explained Variance &amp; 2D/3D Visualizations</b><br/>"
        "• Documents that PCA was fitted strictly on <code>X_train</code> (7,000 &times; 11) with target labels excluded.<br/>"
        f"• Reports exact variance retained: <b>{summary_m3['evr_2_total']*100:.2f}%</b> for 2-component PCA and <b>{summary_m3['evr_3_total']*100:.2f}%</b> for 3-component PCA.<br/>"
        "• Presents <b>Figure 1</b> (2D and 3D scatter plots of the 1,500 test samples), visually proving that Stayed (0) and Churned (1) overlap heavily.",
        styles['body']
    ))
    story.append(Paragraph(
        "<b>Page 2: Retrained Classifiers, M2 vs M3 Comparison &amp; Conclusions</b><br/>"
        "• Presents <b>Table 1</b> and <b>Figure 2</b> comparing GaussianNB and Decision Tree across No PCA (M2), 2-Comp PCA (M3), and 3-Comp PCA (M3).<br/>"
        "• Explains why both models degraded: 60%–72% of variance was discarded, diluting key discriminative features (<code>Age</code>, <code>NumOfProducts</code>, "
        "<code>Geography_Germany</code>) into overlapping linear combinations.",
        styles['body']
    ))

    story.append(Paragraph("3. Complete Comparison Summary (M2 vs M3)", styles['h1']))
    headers = [
        Paragraph("Model &amp; Feature Set", styles['table_header']), Paragraph("Accuracy", styles['table_header']),
        Paragraph("Macro Prec", styles['table_header']), Paragraph("Macro Rec", styles['table_header']),
        Paragraph("Macro F1", styles['table_header']), Paragraph("Class 0 F1", styles['table_header']), Paragraph("Class 1 F1", styles['table_header'])
    ]
    rows = [headers]
    for r in summary_m3['results']:
        rows.append([
            Paragraph(r['Model'], styles['table_cell']),
            Paragraph(f"{r['Accuracy']:.4f}", styles['table_cell']),
            Paragraph(f"{r['Macro Precision']:.4f}", styles['table_cell']),
            Paragraph(f"{r['Macro Recall']:.4f}", styles['table_cell']),
            Paragraph(f"<b>{r['Macro F1']:.4f}</b>", styles['table_cell']),
            Paragraph(f"{r['Class 0 F1']:.4f}", styles['table_cell']),
            Paragraph(f"<b>{r['Class 1 F1']:.4f}</b>", styles['table_cell'])
        ])
    t_comp = Table(rows, colWidths=[2.0*inch, 0.75*inch, 0.8*inch, 0.8*inch, 0.75*inch, 0.85*inch, 0.85*inch])
    t_comp.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#1a365d")),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor("#cccccc")),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor("#ffffff"), colors.HexColor("#f8f9fa")]),
    ]))
    story.append(t_comp)

    doc.build(story, canvasmaker=NumberedCanvasBuilder("Milestone 3 Project & Report Walkthrough"))

# ==============================================================================
# PDF 3: COMBINED M2 + M3 EVALUATION Q&A DEFENSE GUIDE
# ==============================================================================
def generate_evaluation_qa_pdf(output_path):
    doc = SimpleDocTemplate(output_path, pagesize=letter, leftMargin=54, rightMargin=54, topMargin=54, bottomMargin=54)
    styles = get_custom_styles()
    story = make_header_banner(
        "Milestones 2 &amp; 3: Combined Oral Evaluation Q&amp;A Guide",
        "Anticipated Professor Questions &amp; Defensible Answers (Evaluated Together in One Session)",
        styles
    )

    story.append(Paragraph("Note: Milestones 2 and 3 are evaluated together in one session. Below are the key PCA &amp; combined M2/M3 questions.", styles['callout']))

    qas = [
        ("Q1: Why did you fit PCA on the training features only, and why did you exclude the target labels?",
         "PCA is an unsupervised technique that computes the covariance matrix and eigenvectors of the input features. Fitting on validation or test data would leak test variance into the projection axes (data leakage). Excluding target labels ensures PCA finds directions of maximum feature variance without supervision."),
        ("Q2: Why did 2-component and 3-component PCA only retain 28.32% and 40.15% of the variance?",
         "In Milestone 1, our correlation heatmap showed that the 11 bank features have very low linear correlation (most near 0, strongest is -0.304 between Balance and NumOfProducts). When features are uncorrelated, variance is spread evenly across all 11 dimensions, so 2 or 3 principal components cannot capture most of the information."),
        ("Q3: Why did GaussianNB's Class 1 F1 drop to 0.0000 after PCA?",
         "In 2D and 3D PCA space, the Stayed (0) and Churned (1) classes overlap heavily. Because the training prior heavily favors Class 0 (79.63% vs 20.37%), the overlapping Gaussian likelihoods cannot overcome the 4-to-1 prior, causing GaussianNB to predict Class 0 for every test sample (79.67% Accuracy, 0.0000 Class 1 F1)."),
        ("Q4: Why did Decision Tree also drop from 0.7696 Macro F1 (M2) to 0.5252 / 0.5023 (M3)?",
         "Decision Trees make axis-aligned splits on individual features (e.g., Age > 42, NumOfProducts >= 3, Geography_Germany == 1). PCA rotates the coordinate system into linear combinations of all 11 features and discards 60%–72% of the variance, diluting those sharp thresholds."),
        ("Q5: Does PCA ever help Naive Bayes? (Connection to Milestone 2)",
         "Yes, in datasets with highly correlated features! PCA produces orthogonal (uncorrelated) components, which actually satisfies Naive Bayes' conditional independence assumption. However, on our dataset, the cost of losing 60%–72% of the variance in 2D/3D far outweighed the benefit of decorrelation."),
        ("Q6: Review of Milestone 2 Key Points (For Combined Evaluation)",
         "• Data Leakage: Fitted imputer, OHE, and StandardScaler on X_train only.<br/>"
         "• Direct Bayes vs GaussianNB: Matched within 2.00 &times; 10^-15 using log-sum-exp.<br/>"
         "• Imbalance: Accuracy (~80%) is misleading; Macro F1 and Class 1 Recall are the honest metrics.")
    ]

    for q, a in qas:
        story.append(Paragraph(q, styles['question']))
        story.append(Paragraph(f"<b>Answer:</b> {a}", styles['answer']))

    doc.build(story, canvasmaker=NumberedCanvasBuilder("Milestones 2 & 3 Evaluation Q&A"))

if __name__ == "__main__":
    p1 = os.path.join(BASE_DIR, "Hloz_M3_Code_Explanation.pdf")
    p2 = os.path.join(BASE_DIR, "Hloz_M3_Project_and_Report_Walkthrough.pdf")
    p3 = os.path.join(BASE_DIR, "Hloz_M3_Evaluation_Questions_and_Answers.pdf")

    generate_code_explanation_pdf(p1)
    generate_project_and_report_pdf(p2)
    generate_evaluation_qa_pdf(p3)

    os.makedirs(M3_SUBMIT_DIR, exist_ok=True)
    for p in [p1, p2, p3]:
        shutil.copy(p, os.path.join(M3_SUBMIT_DIR, os.path.basename(p)))
    print("All 3 Milestone 3 explanation PDFs generated and copied to m3 submit!")
