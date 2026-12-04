"""
create_report_m3.py
===================
NETW504 Random Signals and Noise - Milestone 3 (PCA)
Team Name: Hloz

Generates Hloz_M3_Report.pdf:
- Strictly at most 2 pages (as required by Milestone 3 specification)
- Describes the PCA plots, the two classifiers, and how their results changed from Milestone 2.
"""

import os
import json
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak, HRFlowable
)
from reportlab.pdfgen import canvas

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FIGURES_DIR = os.path.join(BASE_DIR, "figures")
PDF_PATH = os.path.join(BASE_DIR, "Hloz_M3_Report.pdf")
JSON_PATH = os.path.join(BASE_DIR, "summary_data_m3.json")

with open(JSON_PATH, "r") as f:
    summary_m3 = json.load(f)

class SimpleNumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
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
            self.drawString(54, letter[1] - 36, "NETW504 Random Signals & Noise — Milestone 3 (PCA) Report | Team Hloz")
            self.setStrokeColor(colors.HexColor("#cccccc"))
            self.setLineWidth(0.5)
            self.line(54, letter[1] - 42, letter[0] - 54, letter[1] - 42)
        self.drawRightString(letter[0] - 54, 30, f"Page {self._pageNumber} of {page_count}")
        self.drawString(54, 30, "NETW504: Principal Component Analysis — Fall 2026")
        self.setStrokeColor(colors.HexColor("#cccccc"))
        self.setLineWidth(0.5)
        self.line(54, 42, letter[0] - 54, 42)
        self.restoreState()

def build_pdf():
    doc = SimpleDocTemplate(
        PDF_PATH,
        pagesize=letter,
        leftMargin=54,
        rightMargin=54,
        topMargin=50,
        bottomMargin=50
    )
    styles = getSampleStyleSheet()

    title_style = ParagraphStyle('DocTitle', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=16.5, leading=20, textColor=colors.HexColor("#1a365d"), spaceAfter=3)
    subtitle_style = ParagraphStyle('DocSubTitle', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=10, leading=13, textColor=colors.HexColor("#2b6cb0"), spaceAfter=4)
    meta_style = ParagraphStyle('DocMeta', parent=styles['Normal'], fontName='Helvetica', fontSize=8, leading=11, textColor=colors.HexColor("#333333"))
    h1_style = ParagraphStyle('H1_Custom', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=11, leading=14, textColor=colors.HexColor("#1a365d"), spaceBefore=7, spaceAfter=3)
    body_style = ParagraphStyle('Body_Custom', parent=styles['Normal'], fontName='Helvetica', fontSize=8.2, leading=11, textColor=colors.HexColor("#222222"), spaceAfter=4)
    caption_style = ParagraphStyle('Caption_Custom', parent=styles['Normal'], fontName='Helvetica-Oblique', fontSize=7.2, leading=9, textColor=colors.HexColor("#555555"), alignment=1, spaceAfter=4)
    table_cell = ParagraphStyle('TableCell', parent=styles['Normal'], fontName='Helvetica', fontSize=7.3, leading=9.3, textColor=colors.HexColor("#222222"))
    table_cell_center = ParagraphStyle('TableCellCenter', parent=styles['Normal'], fontName='Helvetica', fontSize=7.3, leading=9.3, alignment=1, textColor=colors.HexColor("#222222"))
    table_header = ParagraphStyle('TableHeader', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=7.3, leading=9.3, textColor=colors.white, alignment=1)

    story = []

    # ================= PAGE 1 =================
    story.append(Paragraph("NETW504: Random Signals and Noise", subtitle_style))
    story.append(Paragraph("Milestone 3 — Principal Component Analysis (PCA) Report", title_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor("#1a365d"), spaceBefore=2, spaceAfter=5))

    meta_text = """
    <b>Instructor:</b> Prof. Talal Elshabrawy &nbsp;|&nbsp; <b>Team Name:</b> Hloz<br/>
    <b>Team Members:</b> Mazen Mohamed Hamdy Altelbany (64-12371), Malak Sherif Mohamed (64-10784), Suhad Eyhab Rasheed (64-31506), Sama Ismael Ahel (64-19880)<br/>
    <b>Dataset:</b> Bank Customer Churn Prediction (Reusing M2 Stratified 70/15/15 Splits &amp; Training-Fitted Preprocessor)
    """
    story.append(Paragraph(meta_text, meta_style))
    story.append(Spacer(1, 4))

    story.append(Paragraph("1. PCA Setup &amp; Explained Variance", h1_style))
    evr2 = summary_m3['evr_2']
    evr3 = summary_m3['evr_3']
    story.append(Paragraph(
        "We reused the exact standardized 11-feature representation and stratified splits from Milestone 2 (7,000 Train, 1,500 Val, 1,500 Test). "
        "Two unsupervised PCA models (<code>n_components=2</code> and <code>n_components=3</code>) were <b>fitted strictly on training features only</b> "
        "(keeping target labels outside PCA) and used to transform validation and test sets:<br/>"
        f"• <b>2-Component PCA:</b> PC1 = {evr2[0]*100:.2f}%, PC2 = {evr2[1]*100:.2f}% &rarr; <b>Total Variance Retained = {summary_m3['evr_2_total']*100:.2f}%</b>.<br/>"
        f"• <b>3-Component PCA:</b> PC1 = {evr3[0]*100:.2f}%, PC2 = {evr3[1]*100:.2f}%, PC3 = {evr3[2]*100:.2f}% &rarr; <b>Total Variance Retained = {summary_m3['evr_3_total']*100:.2f}%</b>.",
        body_style
    ))

    story.append(Paragraph("2. Visualization of 2D &amp; 3D PCA Projections", h1_style))
    story.append(Paragraph(
        "Figure 1 displays the 2D (PC1 vs PC2) and 3D (PC1, PC2, PC3; interactive Plotly in the notebook) projections of the same 1,500 test samples, "
        "colored by actual class (<code>0 = Stayed</code> in blue, <code>1 = Churned</code> in orange). Both projections show substantial class overlap: "
        "because the 11 bank features have very low linear correlation (as established in Milestone 1), compressing them into 2 or 3 orthogonal axes "
        "discards 60%–72% of total variance and does not yield a linearly separable subspace.",
        body_style
    ))
    story.append(Spacer(1, 3))

    img_pca = Image(os.path.join(FIGURES_DIR, "fig1_pca_2d_3d.png"), width=6.8*inch, height=2.75*inch)
    story.append(img_pca)
    story.append(Paragraph("<b>Figure 1:</b> 2D (left) and 3D (right) PCA projections of the untouched test set (1,500 samples) colored by actual class.", caption_style))

    story.append(PageBreak())

    # ================= PAGE 2 =================
    story.append(Paragraph("3. Retrained Classifiers &amp; Comparison with Milestone 2", h1_style))
    story.append(Paragraph(
        "We retrained <b>Gaussian Naive Bayes</b> (<code>GaussianNB</code>) and <b>Decision Tree</b> (<code>max_depth=8, min_samples_split=20, "
        "min_samples_leaf=10</code>) on both the 2-component and 3-component PCA training datasets, and evaluated them on the same untouched test set "
        "against Milestone 2 (No PCA, 11 features). Results are summarized in Table 1 and Figure 2.",
        body_style
    ))

    headers = [
        Paragraph("Model &amp; Feature Set", table_header), Paragraph("Accuracy", table_header),
        Paragraph("Macro Prec", table_header), Paragraph("Macro Rec", table_header),
        Paragraph("Macro F1", table_header), Paragraph("Class 0 F1", table_header), Paragraph("Class 1 F1", table_header)
    ]
    rows = [headers]
    for r in summary_m3['results']:
        rows.append([
            Paragraph(r['Model'], table_cell),
            Paragraph(f"{r['Accuracy']:.4f}", table_cell_center),
            Paragraph(f"{r['Macro Precision']:.4f}", table_cell_center),
            Paragraph(f"{r['Macro Recall']:.4f}", table_cell_center),
            Paragraph(f"<b>{r['Macro F1']:.4f}</b>", table_cell_center),
            Paragraph(f"{r['Class 0 F1']:.4f}", table_cell_center),
            Paragraph(f"<b>{r['Class 1 F1']:.4f}</b>", table_cell_center)
        ])
    t_comp = Table(rows, colWidths=[2.0*inch, 0.75*inch, 0.8*inch, 0.8*inch, 0.75*inch, 0.85*inch, 0.85*inch])
    t_comp.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#1a365d")),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2.5),
        ('TOPPADDING', (0, 0), (-1, -1), 2.5),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor("#cccccc")),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor("#ffffff"), colors.HexColor("#f8f9fa")]),
    ]))
    story.append(t_comp)
    story.append(Spacer(1, 4))

    img_comp = Image(os.path.join(FIGURES_DIR, "fig2_pca_comparison.png"), width=6.8*inch, height=2.55*inch)
    story.append(img_comp)
    story.append(Paragraph("<b>Figure 2:</b> Test Accuracy and Macro F1 comparison between Milestone 2 (No PCA) and Milestone 3 (2-Comp &amp; 3-Comp PCA).", caption_style))

    story.append(Paragraph("4. How Results Changed from Milestone 2 &amp; Conclusions", h1_style))
    story.append(Paragraph(
        "• <b>Gaussian Naive Bayes:</b> Without PCA (M2), GaussianNB achieved <b>82.47%</b> Accuracy and <b>0.6722</b> Macro F1 (Class 1 F1 = 0.4486). "
        "With 2-component and 3-component PCA, Macro F1 dropped sharply to <b>0.4434</b> and Class 1 F1 collapsed to <b>0.0000</b>. Because PCA mixes "
        "weakly correlated features into overlapping Gaussian blobs, the ~80% prior completely dominates and the model predicts only Class 0.<br/>"
        "• <b>Decision Tree (depth=8):</b> Without PCA (M2), Decision Tree achieved <b>86.73%</b> Accuracy and <b>0.7696</b> Macro F1 (Class 1 F1 = 0.6195). "
        "Under 2-component and 3-component PCA, Macro F1 fell to <b>0.5252</b> and <b>0.5023</b> (Class 1 F1 = 0.1653 and 0.1203). Decision Trees rely on "
        "axis-aligned thresholds on sharp original features (e.g., <code>Age</code>, <code>NumOfProducts</code>, <code>Geography_Germany</code>), which are "
        "diluted by PCA's linear combinations.<br/>"
        "• <b>Conclusion:</b> Dimensionality reduction via 2D/3D PCA is counterproductive on this dataset because the original features are already "
        "nearly uncorrelated, meaning aggressive compression discards essential discriminative information.",
        body_style
    ))

    doc.build(story, canvasmaker=SimpleNumberedCanvas)
    print(f"Milestone 3 Report successfully compiled at: {PDF_PATH}")

if __name__ == "__main__":
    build_pdf()
