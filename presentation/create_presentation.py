"""
create_presentation.py
======================
NETW504 Random Signals and Noise - Milestones 2 & 3 Combined Presentation
Team Name: Hloz

Generates a 12-slide, 10-minute widescreen (16:9) PowerPoint deck:
  presentation/Hloz_M2_M3_Presentation.pptx
Includes embedded high-res figures, clean typography, visual hierarchy,
and full timed speaker notes (total = 10:00).
"""

import os
import shutil
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(BASE_DIR)
M2_FIG_DIR = os.path.join(ROOT_DIR, "milestone 2", "figures")
M3_FIG_DIR = os.path.join(ROOT_DIR, "milestone3", "figures")
M3_SUBMIT_DIR = os.path.join(ROOT_DIR, "m3 submit")
OUT_PPTX = os.path.join(BASE_DIR, "Hloz_M2_M3_Presentation.pptx")

# Palette (Midnight Navy + Crisp Slate + Electric Blue + Warm Amber)
NAVY = RGBColor(0x10, 0x2A, 0x43)       # Dominant dark background / titles
DEEP_BLUE = RGBColor(0x1A, 0x36, 0x5D)  # Primary header text
ACCENT_BLUE = RGBColor(0x2B, 0x6C, 0xB0)# Secondary accent
AMBER = RGBColor(0xDD, 0x6B, 0x20)      # Sharp accent (matches Churn class)
ICE_BLUE = RGBColor(0xD9, 0xE8, 0xF5)   # Soft highlight on dark
BG_LIGHT = RGBColor(0xF8, 0xFA, 0xFC)   # Light slide background
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
TEXT_DARK = RGBColor(0x1E, 0x29, 0x3B)
TEXT_MUTED = RGBColor(0x64, 0x74, 0x8B)
CARD_BORDER = RGBColor(0xCB, 0xD5, 0xE1)

FONT_HEAD = "Trebuchet MS"
FONT_BODY = "Calibri"

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK_LAYOUT = prs.slide_layouts[6]


def set_bg(slide, color):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_notes(slide, text):
    notes_slide = slide.notes_slide
    tf = notes_slide.notes_text_frame
    tf.text = text


def add_header(slide, section_tag, title_text, slide_num, time_tag):
    set_bg(slide, BG_LIGHT)
    # Top thin navy bar
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.12))
    bar.fill.solid()
    bar.fill.fore_color.rgb = NAVY
    bar.line.fill.background()

    # Section tag pill
    tag_box = slide.shapes.add_textbox(Inches(0.6), Inches(0.28), Inches(6.0), Inches(0.3))
    tf_tag = tag_box.text_frame
    tf_tag.word_wrap = True
    tf_tag.margin_left = tf_tag.margin_top = tf_tag.margin_right = tf_tag.margin_bottom = 0
    p_tag = tf_tag.paragraphs[0]
    p_tag.text = section_tag.upper()
    p_tag.font.name = FONT_HEAD
    p_tag.font.size = Pt(11)
    p_tag.font.bold = True
    p_tag.font.color.rgb = AMBER

    # Slide title
    title_box = slide.shapes.add_textbox(Inches(0.6), Inches(0.55), Inches(11.8), Inches(0.6))
    tf_t = title_box.text_frame
    tf_t.word_wrap = True
    tf_t.margin_left = tf_t.margin_top = tf_t.margin_right = tf_t.margin_bottom = 0
    p_t = tf_t.paragraphs[0]
    p_t.text = title_text
    p_t.font.name = FONT_HEAD
    p_t.font.size = Pt(28)
    p_t.font.bold = True
    p_t.font.color.rgb = NAVY

    # Subtle divider line
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.6), Inches(1.2), Inches(12.133), Inches(0.02))
    line.fill.solid()
    line.fill.fore_color.rgb = CARD_BORDER
    line.line.fill.background()

    # Footer
    foot_l = slide.shapes.add_textbox(Inches(0.6), Inches(7.08), Inches(7.0), Inches(0.3))
    p_fl = foot_l.text_frame.paragraphs[0]
    p_fl.text = "NETW504 Random Signals & Noise  |  Team Hloz  |  Milestones 2 & 3"
    p_fl.font.name = FONT_BODY
    p_fl.font.size = Pt(10)
    p_fl.font.color.rgb = TEXT_MUTED

    foot_r = slide.shapes.add_textbox(Inches(9.5), Inches(7.08), Inches(3.233), Inches(0.3))
    p_fr = foot_r.text_frame.paragraphs[0]
    p_fr.alignment = PP_ALIGN.RIGHT
    p_fr.text = f"{time_tag}   |   Slide {slide_num} / 12"
    p_fr.font.name = FONT_BODY
    p_fr.font.size = Pt(10)
    p_fr.font.bold = True
    p_fr.font.color.rgb = ACCENT_BLUE


def add_card(slide, left, top, width, height, accent_color=ACCENT_BLUE, bg_color=WHITE):
    card = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    card.fill.solid()
    card.fill.fore_color.rgb = bg_color
    card.line.color.rgb = CARD_BORDER
    card.line.width = Pt(0.75)

    accent = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(0.08), Inches(height))
    accent.fill.solid()
    accent.fill.fore_color.rgb = accent_color
    accent.line.fill.background()
    return card


def add_bullets(slide, left, top, width, height, items, font_size=14, space_after=8):
    box = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.04)
    for idx, (bold_prefix, body_text) in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        r0 = p.add_run()
        r0.text = "▪  "
        r0.font.name = FONT_BODY
        r0.font.size = Pt(font_size)
        r0.font.bold = True
        r0.font.color.rgb = AMBER

        if bold_prefix:
            r1 = p.add_run()
            r1.text = bold_prefix + " "
            r1.font.name = FONT_BODY
            r1.font.size = Pt(font_size)
            r1.font.bold = True
            r1.font.color.rgb = NAVY

        r2 = p.add_run()
        r2.text = body_text
        r2.font.name = FONT_BODY
        r2.font.size = Pt(font_size)
        r2.font.color.rgb = TEXT_DARK
    return box


def add_stat_card(slide, left, top, width, height, big_num, label, sublabel, accent=ACCENT_BLUE):
    add_card(slide, left, top, width, height, accent_color=accent)
    tb = slide.shapes.add_textbox(Inches(left + 0.22), Inches(top + 0.16), Inches(width - 0.35), Inches(height - 0.25))
    tf = tb.text_frame
    tf.word_wrap = True
    p1 = tf.paragraphs[0]
    p1.text = big_num
    p1.font.name = FONT_HEAD
    p1.font.size = Pt(34)
    p1.font.bold = True
    p1.font.color.rgb = accent

    p2 = tf.add_paragraph()
    p2.text = label
    p2.font.name = FONT_HEAD
    p2.font.size = Pt(14)
    p2.font.bold = True
    p2.font.color.rgb = NAVY
    p2.space_before = Pt(2)

    p3 = tf.add_paragraph()
    p3.text = sublabel
    p3.font.name = FONT_BODY
    p3.font.size = Pt(11.5)
    p3.font.color.rgb = TEXT_MUTED
    p3.space_before = Pt(3)


def add_image_fit(slide, img_path, left, top, max_w, max_h):
    from PIL import Image as PILImage
    with PILImage.open(img_path) as im:
        iw, ih = im.size
    aspect = iw / ih
    box_aspect = max_w / max_h
    if aspect > box_aspect:
        w = max_w
        h = max_w / aspect
        y = top + (max_h - h) / 2
        x = left
    else:
        h = max_h
        w = max_h * aspect
        x = left + (max_w - w) / 2
        y = top
    # White frame behind image
    frame = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x - 0.06), Inches(y - 0.06), Inches(w + 0.12), Inches(h + 0.12))
    frame.fill.solid()
    frame.fill.fore_color.rgb = WHITE
    frame.line.color.rgb = CARD_BORDER
    frame.line.width = Pt(0.75)
    slide.shapes.add_picture(img_path, Inches(x), Inches(y), width=Inches(w), height=Inches(h))


# ==============================================================================
# SLIDE 1: TITLE SLIDE (0:00 - 0:40)
# ==============================================================================
s1 = prs.slides.add_slide(BLANK_LAYOUT)
set_bg(s1, NAVY)

# Decorative left amber accent bar
bar1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.4), Inches(0.12), Inches(4.6))
bar1.fill.solid()
bar1.fill.fore_color.rgb = AMBER
bar1.line.fill.background()

# Subtle geometric right accent block
geo = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(10.6), Inches(0), Inches(2.733), Inches(7.5))
geo.fill.solid()
geo.fill.fore_color.rgb = DEEP_BLUE
geo.line.fill.background()

# Course tag
tb = s1.shapes.add_textbox(Inches(1.2), Inches(1.4), Inches(9.0), Inches(0.5))
p = tb.text_frame.paragraphs[0]
p.text = "NETW504 — RANDOM SIGNALS AND NOISE  |  FALL 2026"
p.font.name = FONT_HEAD
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = AMBER

# Main Title
tb2 = s1.shapes.add_textbox(Inches(1.2), Inches(1.95), Inches(9.1), Inches(2.1))
tf2 = tb2.text_frame
tf2.word_wrap = True
p2 = tf2.paragraphs[0]
p2.text = "Bank Customer Churn Prediction:\nBayesian Estimation, ML & PCA"
p2.font.name = FONT_HEAD
p2.font.size = Pt(40)
p2.font.bold = True
p2.font.color.rgb = WHITE

# Subtitle
tb3 = s1.shapes.add_textbox(Inches(1.2), Inches(4.1), Inches(9.0), Inches(0.7))
tf3 = tb3.text_frame
tf3.word_wrap = True
p3 = tf3.paragraphs[0]
p3.text = "End-to-End Statistical Modeling from Milestones 1 & 2 through Milestone 3 (PCA)"
p3.font.name = FONT_BODY
p3.font.size = Pt(18)
p3.font.color.rgb = ICE_BLUE

# Team & Instructor metadata
tb4 = s1.shapes.add_textbox(Inches(1.2), Inches(5.0), Inches(9.0), Inches(1.6))
tf4 = tb4.text_frame
tf4.word_wrap = True
p4 = tf4.paragraphs[0]
p4.text = "Team Hloz   |   Instructor: Prof. Talal Elshabrawy"
p4.font.name = FONT_HEAD
p4.font.size = Pt(15)
p4.font.bold = True
p4.font.color.rgb = WHITE
p4.space_after = Pt(6)

p5 = tf4.add_paragraph()
p5.text = "Mazen Mohamed Hamdy Altelbany (64-12371)  •  Malak Sherif Mohamed (64-10784)\nSuhad Eyhab Rasheed (64-31506)  •  Sama Ismael Ahel (64-19880)"
p5.font.name = FONT_BODY
p5.font.size = Pt(13)
p5.font.color.rgb = ICE_BLUE

# Right panel quick summary
tb_r = s1.shapes.add_textbox(Inches(10.85), Inches(2.0), Inches(2.25), Inches(3.8))
tf_r = tb_r.text_frame
tf_r.word_wrap = True
for idx, (num, lbl) in enumerate([("10,000", "Bank Records"), ("4", "Models Evaluated"), ("2D & 3D", "PCA Projections"), ("10 min", "Presentation")]):
    pr = tf_r.paragraphs[0] if idx == 0 else tf_r.add_paragraph()
    pr.text = num
    pr.font.name = FONT_HEAD
    pr.font.size = Pt(24)
    pr.font.bold = True
    pr.font.color.rgb = AMBER
    pr.space_before = Pt(10 if idx > 0 else 0)
    pr2 = tf_r.add_paragraph()
    pr2.text = lbl
    pr2.font.name = FONT_BODY
    pr2.font.size = Pt(12)
    pr2.font.color.rgb = ICE_BLUE

add_notes(s1, """[0:00 - 0:40 | 40 seconds]
Good morning/afternoon everyone. We are Team Hloz, and today we are presenting our NETW504 Random Signals and Noise project on Bank Customer Churn Prediction.
Over the next 10 minutes, we will walk you through the logic connecting our entire pipeline: how our Milestone 1 exploratory analysis shaped Milestone 2's Bayesian estimation and conventional machine learning models, and how Milestone 3's Principal Component Analysis tested whether dimensionality reduction helps or hurts on this dataset.""")

# ==============================================================================
# SLIDE 2: PROJECT ROADMAP & PROBLEM FRAMING (0:40 - 1:30)
# ==============================================================================
s2 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s2, "01  |  Project Roadmap", "From Signal Detection to Machine Learning & PCA", 2, "0:40 – 1:30")

add_stat_card(s2, 0.6, 1.45, 3.85, 1.55, "10,000", "Customer Records", "Zero missing values, zero duplicates (Kaggle Churn_Modelling.csv)", ACCENT_BLUE)
add_stat_card(s2, 4.74, 1.45, 3.85, 1.55, "79.6% / 20.4%", "Class Imbalance (4:1)", "Target Exited: 0 = Stayed (7,963) vs 1 = Churned (2,037)", AMBER)
add_stat_card(s2, 8.88, 1.45, 3.85, 1.55, "11 Features", "Clean Model Inputs", "8 numerical + 3 one-hot dummies (ID columns dropped)", DEEP_BLUE)

# Three connected milestone cards
milestones = [
    ("Milestone 1: EDA", ACCENT_BLUE, [
        ("Distributions:", "CreditScore bell-shaped; Age right-skewed; Balance 36% zero-inflated."),
        ("Correlations:", "Very low linear correlation overall (max: Balance vs NumOfProducts = -0.304)."),
        ("Key Takeaway:", "Imbalance means accuracy alone is deceptive.")
    ]),
    ("Milestone 2: Bayes & ML", AMBER, [
        ("Direct Bayes:", "Empirical priors + Gaussian likelihoods computed from scratch via log-sum-exp."),
        ("Models:", "GaussianNB, Decision Tree (depth=8), and Logistic Regression (C=1.0)."),
        ("Key Takeaway:", "Decision Tree wins (Macro F1 = 0.7696) via non-linear splits.")
    ]),
    ("Milestone 3: PCA", DEEP_BLUE, [
        ("Compression:", "2-component (28.3% var) and 3-component (40.2% var) PCA on X_train only."),
        ("Visuals:", "2D scatter + interactive rotatable 3D Plotly projection."),
        ("Key Takeaway:", "PCA hurts both classifiers due to 60–72% variance loss.")
    ])
]

for idx, (m_title, m_col, m_bullets) in enumerate(milestones):
    left = 0.6 + idx * 4.14
    add_card(s2, left, 3.3, 3.85, 3.5, accent_color=m_col)
    th = s2.shapes.add_textbox(Inches(left + 0.2), Inches(3.45), Inches(3.5), Inches(0.4))
    ph = th.text_frame.paragraphs[0]
    ph.text = m_title
    ph.font.name = FONT_HEAD
    ph.font.size = Pt(16)
    ph.font.bold = True
    ph.font.color.rgb = m_col
    add_bullets(s2, left + 0.2, 3.92, 3.5, 2.7, m_bullets, font_size=12.5, space_after=8)

add_notes(s2, """[0:40 - 1:30 | 50 seconds]
In Random Signals terms, predicting customer churn is a binary hypothesis testing problem: H0 is customer stayed, H1 is customer churned, based on a noisy 11-dimensional observation vector.
From Milestone 1, three facts governed everything that followed:
First, 10,000 clean records with zero missing values.
Second, a 4-to-1 class imbalance (79.6% stayed vs 20.4% churned), which means a dummy classifier gets 80% accuracy while catching zero churners.
Third, very low linear correlation between features—the strongest is only -0.304 between Balance and NumOfProducts. Keep that fact in mind, because it directly explains our Milestone 3 PCA results.""")

# ==============================================================================
# SLIDE 3: DATASET PREPARATION & ZERO DATA LEAKAGE (1:30 - 2:20)
# ==============================================================================
s3 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s3, "02  |  Data Hygiene", "Stratified Splitting & Leakage-Free Preprocessing", 3, "1:30 – 2:20")

add_card(s3, 0.6, 1.45, 5.2, 5.35, accent_color=ACCENT_BLUE)
add_bullets(s3, 0.85, 1.65, 4.75, 4.95, [
    ("Dropped IDs:", "Removed RowNumber, CustomerId, and Surname so models cannot memorize arbitrary database keys."),
    ("Stratified 70 / 15 / 15 Split:", "7,000 Train, 1,500 Validation, 1,500 Untouched Test (random_state=42). Stratification preserves the exact 20.37% churn rate across every split."),
    ("Fit Strictly on Train Only:", "SimpleImputer (median/mode), StandardScaler, and OneHotEncoder(drop='first') are fitted ONLY on X_train_raw, then applied to transform Val and Test."),
    ("Why drop='first'?", "Avoids the dummy variable trap (perfect multicollinearity): Geography → Germany, Spain; Gender → Male."),
    ("Zero Test Leakage:", "The 1,500 test samples are NEVER used for scaling, encoding, PCA fitting, or hyperparameter tuning.")
], font_size=13.5, space_after=11)

add_image_fit(s3, os.path.join(M2_FIG_DIR, "fig1_splits_and_priors.png"), 6.05, 1.45, 6.68, 5.35)

add_notes(s3, """[1:30 - 2:20 | 50 seconds]
Before training any model, we enforced strict data hygiene.
We dropped the three ID columns and performed a two-stage stratified split: 70% training, 15% validation for model selection, and 15% untouched test.
Most importantly, every preprocessor—median/mode imputation, StandardScaler, and OneHotEncoder with drop='first'—was fitted exclusively on the 7,000 training rows. If we had scaled before splitting, test-set means and variances would have leaked into training.
As shown in Figure 1 on the right, stratification kept the exact 79.6% vs 20.4% class ratio across all three splits.""")

# ==============================================================================
# SLIDE 4: BAYESIAN ESTIMATION FROM SCRATCH (2:20 - 3:15)
# ==============================================================================
s4 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s4, "03  |  Milestone 2 — Bayesian Estimation", "Direct Bayes' Theorem & Numerical Stability", 4, "2:20 – 3:15")

# Formula banner
fbox = s4.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.6), Inches(1.45), Inches(12.133), Inches(1.05))
fbox.fill.solid()
fbox.fill.fore_color.rgb = NAVY
fbox.line.fill.background()
tf_f = fbox.text_frame
tf_f.word_wrap = True
pf1 = tf_f.paragraphs[0]
pf1.alignment = PP_ALIGN.CENTER
pf1.text = "score_k(x_i) = P(Y=k) × ∏_j p(x_ij | Y=k)      ;      P(Y=k | x_i) = score_k(x_i) / Σ_c score_c(x_i)"
pf1.font.name = "Consolas"
pf1.font.size = Pt(17)
pf1.font.bold = True
pf1.font.color.rgb = WHITE
pf2 = tf_f.add_paragraph()
pf2.alignment = PP_ALIGN.CENTER
pf2.text = "Empirical Training Priors:   P(Y=0) = 5,574 / 7,000 = 0.7963 (79.63%)    |    P(Y=1) = 1,426 / 7,000 = 0.2037 (20.37%)"
pf2.font.name = FONT_BODY
pf2.font.size = Pt(13)
pf2.font.color.rgb = ICE_BLUE
pf2.space_before = Pt(4)

# Left card: Implementation Mechanics
add_card(s4, 0.6, 2.75, 5.9, 4.05, accent_color=ACCENT_BLUE)
th_l = s4.shapes.add_textbox(Inches(0.85), Inches(2.9), Inches(5.4), Inches(0.4))
p_hl = th_l.text_frame.paragraphs[0]
p_hl.text = "How We Computed Posteriors from Scratch"
p_hl.font.name = FONT_HEAD
p_hl.font.size = Pt(16)
p_hl.font.bold = True
p_hl.font.color.rgb = ACCENT_BLUE

add_bullets(s4, 0.85, 3.38, 5.45, 3.25, [
    ("Gaussian Likelihoods:", "For each class k ∈ {0, 1} and feature j, estimated mean μ_kj and variance σ²_kj strictly on X_train."),
    ("Variance Smoothing:", "Added ε = 10⁻⁹ · σ²_max to prevent division by zero (matches scikit-learn's stability rule)."),
    ("Log-Sum-Exp Trick:", "Multiplying 11 densities risks floating-point underflow (0.0). We sum log-densities and normalize via stable softmax."),
    ("Strict Verification:", "Asserted all 10,000 rows sum to 1.0 and exported Hloz_M2_Bayesian_Posteriors.csv.")
], font_size=13, space_after=9)

# Right card: Rebalancing & Prior Shift
add_card(s4, 6.83, 2.75, 5.9, 4.05, accent_color=AMBER)
th_r = s4.shapes.add_textbox(Inches(7.08), Inches(2.9), Inches(5.4), Inches(0.4))
p_hr = th_r.text_frame.paragraphs[0]
p_hr.text = "Effect of Rebalancing (SMOTE / Undersampling)"
p_hr.font.name = FONT_HEAD
p_hr.font.size = Pt(16)
p_hr.font.bold = True
p_hr.font.color.rgb = AMBER

add_bullets(s4, 7.08, 3.38, 5.45, 3.25, [
    ("Artificial 50/50 Priors:", "Rebalancing forces P_train(Y=0) = P_train(Y=1) = 0.50, removing the 4:1 penalty against churn."),
    ("Boundary Shift:", "Boosts minority recall (catches more churners) by shifting the decision threshold toward Class 0."),
    ("Production Risk:", "Real banking base rate stays ~20%. Uncalibrated 50/50 models trigger excessive False Positives."),
    ("Bayes Recalibration:", "Must adjust deployed posteriors by multiplying by true prior odds: P_true(Y=k) / P_train(Y=k).")
], font_size=13, space_after=9)

add_notes(s4, """[2:20 - 3:15 | 55 seconds]
In Milestone 2, we first computed posterior probabilities directly from Bayes' Theorem—without calling any scikit-learn classifier.
From the 7,000 training samples, our empirical priors are 79.63% Stayed and 20.37% Churned.
Assuming conditional independence, we modeled each feature's class-conditional density as a univariate Gaussian estimated on training data only, with variance smoothing of 1e-9 times max variance.
Crucially, multiplying 11 small densities causes floating-point underflow, so we computed log-scores and normalized via the log-sum-exp softmax trick. Every single one of the 10,000 rows sums to 1.0.
We also analyzed what happens if you rebalance training data with SMOTE: forcing 50/50 priors increases churn recall, but causes excessive false positives on the real 20% population unless recalibrated via Bayes' prior odds ratio.""")

# ==============================================================================
# SLIDE 5: WORKED BAYES EXAMPLE — SAMPLE 5750 (3:15 - 4:15)
# ==============================================================================
s5 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s5, "04  |  Worked Bayes Derivation", "How Feature Evidence Flips the Prior (Customer 5750)", 5, "3:15 – 4:15")

add_card(s5, 0.6, 1.45, 5.05, 5.35, accent_color=AMBER)
add_bullets(s5, 0.85, 1.62, 4.6, 5.0, [
    ("Customer 5750 (Woronoff):", "Actual Class = Churned (1). Age 37, Germany, Inactive, 3 Products, Balance $135,776."),
    ("Starting Prior (4:1 Stay):", "P(Y=0) = 79.63% vs P(Y=1) = 20.37% (Prior Odds = 0.256)."),
    ("Dominant Churn Signals:", "NumOfProducts=3 (LR = 6.50), Geography=Germany (LR = 2.56), Inactive (LR = 1.43), High Balance (LR = 1.32)."),
    ("Log-Score Aggregation:", "log score_0 = -19.4881 vs log score_1 = -17.8576 (Δ = +1.6305 for Churn)."),
    ("Final Posterior Update:", "P(Y=0 | X) = 16.39%  →  P(Y=1 | X) = 83.61%. MAP Decision = 1 (Matches Ground Truth!).")
], font_size=13, space_after=10)

add_image_fit(s5, os.path.join(M2_FIG_DIR, "fig3_worked_example_likelihoods.png"), 5.9, 1.45, 6.83, 5.35)

add_notes(s5, """[3:15 - 4:15 | 60 seconds]
To make Bayes' rule concrete, let's trace our worked example: Test Customer 5750 (Woronoff), who actually churned.
Before seeing any features, the prior strongly favors staying: 79.6% vs 20.4%.
Look at the log-likelihood ratio chart on the right. Orange bars pull toward Churn (LR > 1); blue bars pull toward Stay (LR < 1).
Three features completely overpower the prior: having 3 bank products (likelihood ratio 6.5), residing in Germany (2.56), and being an inactive member (1.43).
When all 11 log-likelihoods are added to the log-priors and normalized via softmax, the churn probability jumps from 20.37% all the way to 83.61%, correctly predicting Class 1.""")

# ==============================================================================
# SLIDE 6: GAUSSIAN NB & CONDITIONAL INDEPENDENCE (4:15 - 5:05)
# ==============================================================================
s6 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s6, "05  |  Bayesian ML — GaussianNB", "Exact Equivalence & Conditional Independence Analysis", 6, "4:15 – 5:05")

add_image_fit(s6, os.path.join(M2_FIG_DIR, "fig2_20_samples_probabilities.png"), 0.6, 1.45, 7.6, 5.35)

add_card(s6, 8.45, 1.45, 4.28, 5.35, accent_color=ACCENT_BLUE)
add_bullets(s6, 8.7, 1.65, 3.85, 4.95, [
    ("Why GaussianNB?", "Standardized continuous features match Gaussian densities; BernoulliNB would binarize and lose signal."),
    ("Machine-Precision Match:", "Max difference vs scratch Bayes across all 1,500 test samples = 2.00 × 10⁻¹⁵."),
    ("Conditional Independence:", "Violated by correlated pairs like Balance & NumOfProducts (-0.304). Naive Bayes double-counts evidence, pushing probabilities toward 0 or 1."),
    ("20-Sample Insight:", "Class 0 samples (left) are confident (>0.73). Several Class 1 samples (right) stay below 0.5 due to the strong 80% Stay prior.")
], font_size=12.8, space_after=10)

add_notes(s6, """[4:15 - 5:05 | 50 seconds]
Next, we trained scikit-learn's GaussianNB and verified it against our manual Bayes code. Across all 1,500 test samples, the maximum probability difference was 2 times 10 to the minus 15—exact machine precision.
We also addressed Dr. Elshabrawy's note on conditional independence: because Balance and NumOfProducts correlate at -0.304, Naive Bayes double-counts correlated evidence, making probabilities slightly overconfident, though the argmax ranking stays robust.
On the left, you see the 20 representative test samples (10 stayed, 10 churned). Loyal customers sit cleanly above 0.70, while moderate churners struggle to cross the 0.5 threshold because of the conservative 80% prior.""")

# ==============================================================================
# SLIDE 7: CONVENTIONAL ML & VALIDATION TUNING (5:05 - 5:55)
# ==============================================================================
s7 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s7, "06  |  Conventional Machine Learning", "Decision Tree & Logistic Regression (Validation-Tuned)", 7, "5:05 – 5:55")

add_image_fit(s7, os.path.join(M2_FIG_DIR, "fig4_validation_tuning.png"), 0.6, 1.45, 12.133, 3.45)

add_card(s7, 0.6, 5.1, 5.9, 1.75, accent_color=AMBER)
add_bullets(s7, 0.85, 5.22, 5.45, 1.5, [
    ("Decision Tree (max_depth = 8):", "Recursive binary splits minimizing Gini Impurity (1 - Σ p_k²). min_samples_split=20, min_samples_leaf=10."),
    ("Tuning Curve:", "Depth < 5 underfits; Depth > 10 overfits training noise. Depth 8 peaks at Val Macro F1 = 0.7417.")
], font_size=12.5, space_after=6)

add_card(s7, 6.83, 5.1, 5.9, 1.75, accent_color=ACCENT_BLUE)
add_bullets(s7, 7.08, 5.22, 5.45, 1.5, [
    ("Logistic Regression (C = 1.0):", "Linear log-odds passed through sigmoid σ(z) = 1 / (1 + e⁻ᶻ) with L2 penalty & lbfgs solver."),
    ("Tuning Curve:", "Very small C (<0.01) over-regularizes weights to zero; C = 1.0 stabilizes at Val Macro F1 = 0.5904.")
], font_size=12.5, space_after=6)

add_notes(s7, """[5:05 - 5:55 | 50 seconds]
To benchmark Naive Bayes, we trained two conventional classifiers on the exact same training split and tuned them strictly on the 1,500-sample validation set—never touching the test set.
For the Decision Tree, we swept max_depth from 2 to 15. You can clearly see the classic bias-variance trade-off on the left: below depth 5 it underfits, above depth 10 training F1 climbs while validation F1 drops. Depth 8 gave the validation peak of 0.7417 Macro F1.
For Logistic Regression on the right, sweeping inverse regularization C showed convergence at C = 1.0 with 0.5904 validation Macro F1.""")

# ==============================================================================
# SLIDE 8: MILESTONE 2 UNTOUCHED TEST EVALUATION (5:55 - 6:50)
# ==============================================================================
s8 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s8, "07  |  Milestone 2 Evaluation", "Untouched Test Set Results & Why Accuracy Misleads", 8, "5:55 – 6:50")

add_image_fit(s8, os.path.join(M2_FIG_DIR, "fig5_confusion_matrices.png"), 0.6, 1.42, 6.55, 5.42)

add_card(s8, 7.38, 1.42, 5.35, 5.42, accent_color=NAVY)
add_bullets(s8, 7.62, 1.6, 4.9, 5.05, [
    ("Why Accuracy Misleads:", "Predicting Stayed (0) for everyone gives 79.67% accuracy with 0% churn recall. Macro F1 is the honest benchmark."),
    ("Winner — Decision Tree (depth=8):", "Acc = 86.73%, Macro F1 = 0.7696, Churn F1 = 0.6195. Catches 53.1% of churners (162 / 305) by isolating non-linear feature interactions."),
    ("Runner-Up — GaussianNB / Direct Bayes:", "Acc = 82.47%, Macro F1 = 0.6722, Churn F1 = 0.4486. Catches 35.1% of churners (107 / 305)."),
    ("Weakest — Logistic Regression (C=1.0):", "Acc = 81.53%, Macro F1 = 0.6013, Churn F1 = 0.3092. Misses 243 / 305 churners (79.7% FN rate) because churn is not linearly separable.")
], font_size=13, space_after=11)

add_notes(s8, """[5:55 - 6:50 | 55 seconds]
Here are the untouched test-set confusion matrices for Milestone 2.
Notice the accuracy trap: Logistic Regression looks fine at 81.5% accuracy, yet it misses 243 out of 305 churners—catching only 20.3% of them! That's because a single linear hyperplane cannot separate non-linear churn pockets.
Gaussian Naive Bayes improves churn detection to 35.1% (Macro F1 0.6722) because class-conditional variances capture spread differences.
The clear winner is Decision Tree (depth 8), achieving 86.73% accuracy and 0.7696 Macro F1, catching 53.1% of churners by combining non-linear thresholds like Age, Geography, and NumOfProducts.""")

# ==============================================================================
# SLIDE 9: MILESTONE 3 — PCA SETUP & VISUALIZATION (6:50 - 7:45)
# ==============================================================================
s9 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s9, "08  |  Milestone 3 — PCA", "2-Component & 3-Component PCA Projections", 9, "6:50 – 7:45")

add_image_fit(s9, os.path.join(M3_FIG_DIR, "fig1_pca_2d_3d.png"), 0.6, 1.45, 12.133, 3.6)

add_stat_card(s9, 0.6, 5.25, 3.85, 1.6, "28.32%", "2-Component Variance", "PC1 = 15.52%  +  PC2 = 12.79% (71.7% discarded)", ACCENT_BLUE)
add_stat_card(s9, 4.74, 5.25, 3.85, 1.6, "40.15%", "3-Component Variance", "PC1 + PC2 + PC3 (11.83%) — 59.9% discarded", AMBER)
add_stat_card(s9, 8.88, 5.25, 3.85, 1.6, "Zero Leakage", "Unsupervised Fit", "PCA fitted on X_train only; y_train excluded", DEEP_BLUE)

add_notes(s9, """[6:50 - 7:45 | 55 seconds]
Now we transition to Milestone 3: Principal Component Analysis.
Reusing the exact Milestone 2 standardized 11-feature splits, we fitted two PCA models—2 components and 3 components—strictly on X_train without passing any target labels, then transformed validation and test.
Look at the explained variance: 2 components retain only 28.32% of variance, and 3 components retain only 40.15%.
In the 2D scatter plot on the left and the 3D projection on the right (which is fully interactive and rotatable with Plotly in our combined notebook), blue Stayed points and orange Churned points overlap heavily. No clean 2D or 3D linear separation exists.""")

# ==============================================================================
# SLIDE 10: MILESTONE 2 VS MILESTONE 3 COMPARISON (7:45 - 8:40)
# ==============================================================================
s10 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s10, "09  |  M2 vs M3 Comparison", "Retraining GaussianNB & Decision Tree on PCA Features", 10, "7:45 – 8:40")

add_image_fit(s10, os.path.join(M3_FIG_DIR, "fig2_pca_comparison.png"), 0.6, 1.45, 12.133, 3.4)

# Compact comparison table at bottom
rows_data = [
    ["Model & Feature Set", "Accuracy", "Macro Prec", "Macro Rec", "Macro F1", "Class 0 F1", "Class 1 F1"],
    ["GaussianNB (M2: No PCA, 11 feats)", "0.8247", "0.7365", "0.6482", "0.6722", "0.8958", "0.4486"],
    ["GaussianNB (M3: 2-Comp / 3-Comp PCA)", "0.7967", "0.3983", "0.5000", "0.4434", "0.8868", "0.0000"],
    ["Decision Tree (M2: No PCA, 11 feats)", "0.8673", "0.8158", "0.7421", "0.7696", "0.9197", "0.6195"],
    ["Decision Tree (M3: 2-Comp PCA)", "0.7980", "0.6633", "0.5375", "0.5252", "0.8851", "0.1653"],
    ["Decision Tree (M3: 3-Comp PCA)", "0.7953", "0.6411", "0.5248", "0.5023", "0.8842", "0.1203"],
]

tbl_shape = s10.shapes.add_table(len(rows_data), 7, Inches(0.6), Inches(5.0), Inches(12.133), Inches(1.92))
tbl = tbl_shape.table
col_widths = [3.633, 1.35, 1.45, 1.45, 1.35, 1.45, 1.45]
for c_i, w in enumerate(col_widths):
    tbl.columns[c_i].width = Inches(w)

for r_i, row in enumerate(rows_data):
    for c_i, val in enumerate(row):
        cell = tbl.cell(r_i, c_i)
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = cell.text_frame.paragraphs[0]
        p.text = val
        p.alignment = PP_ALIGN.LEFT if c_i == 0 else PP_ALIGN.CENTER
        p.font.name = FONT_BODY
        p.font.size = Pt(11)
        if r_i == 0:
            cell.fill.solid()
            cell.fill.fore_color.rgb = NAVY
            p.font.bold = True
            p.font.color.rgb = WHITE
        else:
            cell.fill.solid()
            cell.fill.fore_color.rgb = WHITE if r_i % 2 == 1 else RGBColor(0xF1, 0xF5, 0xF9)
            p.font.bold = (c_i in (4, 6))
            p.font.color.rgb = AMBER if (r_i in (2, 4, 5) and c_i == 6) else TEXT_DARK

add_notes(s10, """[7:45 - 8:40 | 55 seconds]
We retrained GaussianNB and Decision Tree (depth 8) on the 2-component and 3-component PCA training matrices and tested them on the exact same 1,500 test samples.
Both models suffered a steep drop:
- GaussianNB Macro F1 dropped from 0.6722 to 0.4434, and Class 1 F1 collapsed to 0.0000—it predicted Stayed for every single customer!
- Decision Tree Macro F1 fell from 0.7696 to 0.5252 (2-comp) and 0.5023 (3-comp), with Class 1 F1 plunging from 0.6195 down to 0.1653 and 0.1203.""")

# ==============================================================================
# SLIDE 11: THE CORE LOGIC — WHY PCA HURT HERE (8:40 - 9:30)
# ==============================================================================
s11 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s11, "10  |  Synthesis & Engineering Logic", "Why Did PCA Degrade Performance on This Dataset?", 11, "8:40 – 9:30")

reasons = [
    ("1. Uncorrelated Features = No Redundancy", ACCENT_BLUE,
     "Milestone 1 proved our 11 features have very low linear correlation. Because variance is spread evenly across all 11 axes, keeping only 2 or 3 components throws away 60%–72% of total information."),
    ("2. Unsupervised Variance ≠ Class Separation", AMBER,
     "PCA maximizes total feature variance without looking at Exited labels. High-variance directions (like Salary or CreditScore spread) do not align with the directions that separate churners from loyal customers."),
    ("3. Prior Dominance Overwhelms GaussianNB", DEEP_BLUE,
     "Once PCA compresses features into overlapping 2D/3D Gaussian clouds, the weak likelihood ratios can no longer overcome the 4:1 Stay prior (79.6%), causing GaussianNB to predict Class 0 for 100% of test points."),
    ("4. Rotated Axes Break Decision Tree Splits", AMBER,
     "Decision Trees excel at sharp axis-aligned rules (e.g., Age > 42 AND NumOfProducts >= 3). PCA rotates axes into dense linear combinations of all 11 features, diluting those crisp boundaries.")
]

positions = [(0.6, 1.5), (6.83, 1.5), (0.6, 4.25), (6.83, 4.25)]
for (title_r, col_r, desc_r), (lx, ty) in zip(reasons, positions):
    add_card(s11, lx, ty, 5.9, 2.45, accent_color=col_r)
    tb_t = s11.shapes.add_textbox(Inches(lx + 0.25), Inches(ty + 0.2), Inches(5.4), Inches(0.45))
    pt = tb_t.text_frame.paragraphs[0]
    pt.text = title_r
    pt.font.name = FONT_HEAD
    pt.font.size = Pt(16)
    pt.font.bold = True
    pt.font.color.rgb = col_r

    tb_d = s11.shapes.add_textbox(Inches(lx + 0.25), Inches(ty + 0.72), Inches(5.4), Inches(1.55))
    tfd = tb_d.text_frame
    tfd.word_wrap = True
    pd = tfd.paragraphs[0]
    pd.text = desc_r
    pd.font.name = FONT_BODY
    pd.font.size = Pt(13.5)
    pd.font.color.rgb = TEXT_DARK

add_notes(s11, """[8:40 - 9:30 | 50 seconds]
This slide ties Milestones 1, 2, and 3 together into one coherent engineering explanation of WHY PCA hurt:
First, from Milestone 1, our features are nearly uncorrelated, so 2D/3D PCA discards 60 to 72% of variance.
Second, PCA is unsupervised—maximum variance does not mean maximum class separability.
Third, in overlapping 2D/3D Gaussian blobs, GaussianNB's 80% staying prior completely dominates, collapsing churn recall to zero.
Fourth, Decision Trees rely on sharp axis-aligned splits on original features like Age and NumOfProducts; PCA mixes them into rotated linear combinations.
Ironically, while PCA decorrelates features (helping Naive Bayes' independence assumption in theory), losing 60–72% of variance far outweighs that benefit here.""")

# ==============================================================================
# SLIDE 12: CONCLUSIONS & Q&A (9:30 - 10:00)
# ==============================================================================
s12 = prs.slides.add_slide(BLANK_LAYOUT)
set_bg(s12, NAVY)

bar12 = s12.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.1), Inches(0.12), Inches(5.3))
bar12.fill.solid()
bar12.fill.fore_color.rgb = AMBER
bar12.line.fill.background()

tb12_t = s12.shapes.add_textbox(Inches(1.2), Inches(1.05), Inches(11.0), Inches(0.7))
p12 = tb12_t.text_frame.paragraphs[0]
p12.text = "Key Takeaways & Conclusions"
p12.font.name = FONT_HEAD
p12.font.size = Pt(36)
p12.font.bold = True
p12.font.color.rgb = WHITE

takeaways = [
    ("1. Zero Leakage & Exact Math:", "Strict 70/15/15 stratified splits; manual Bayes matched GaussianNB within 2.00 × 10⁻¹⁵."),
    ("2. Honest Metrics Matter:", "Under 80/20 imbalance, Macro F1 and Class 1 Recall expose failures that Accuracy hides."),
    ("3. Best Configuration:", "Decision Tree (depth=8) on full 11 features leads overall (Accuracy 86.73%, Macro F1 0.7696)."),
    ("4. Right Tool for the Data:", "2D/3D PCA is valuable for visual exploration, but hurts classification on uncorrelated tabular features.")
]

tb12_b = s12.shapes.add_textbox(Inches(1.2), Inches(2.0), Inches(11.2), Inches(3.5))
tf12 = tb12_b.text_frame
tf12.word_wrap = True
for idx, (k, v) in enumerate(takeaways):
    p = tf12.paragraphs[0] if idx == 0 else tf12.add_paragraph()
    p.space_after = Pt(14)
    r1 = p.add_run()
    r1.text = k + "  "
    r1.font.name = FONT_HEAD
    r1.font.size = Pt(17)
    r1.font.bold = True
    r1.font.color.rgb = AMBER
    r2 = p.add_run()
    r2.text = v
    r2.font.name = FONT_BODY
    r2.font.size = Pt(16)
    r2.font.color.rgb = ICE_BLUE

tb12_q = s12.shapes.add_textbox(Inches(1.2), Inches(5.75), Inches(11.0), Inches(0.8))
pq = tb12_q.text_frame.paragraphs[0]
pq.text = "Thank You!  We are ready for your questions."
pq.font.name = FONT_HEAD
pq.font.size = Pt(22)
pq.font.bold = True
pq.font.color.rgb = WHITE

add_notes(s12, """[9:30 - 10:00 | 30 seconds]
To wrap up:
1. We maintained strict leakage-free methodology and verified our scratch Bayes math to machine precision (2e-15).
2. Under 80/20 imbalance, Macro F1 and minority recall are the only honest indicators of performance.
3. Decision Tree (depth 8) on the full 11 features is our strongest model at 0.7696 Macro F1.
4. And 2D/3D PCA serves well for visualization, but degrades prediction when original features are uncorrelated.
Thank you—we are now ready for your questions.""")

os.makedirs(BASE_DIR, exist_ok=True)
prs.save(OUT_PPTX)
print(f"Presentation saved to: {OUT_PPTX}")

os.makedirs(M3_SUBMIT_DIR, exist_ok=True)
shutil.copy(OUT_PPTX, os.path.join(M3_SUBMIT_DIR, "Hloz_M2_M3_Presentation.pptx"))
print(f"Copied presentation to: {os.path.join(M3_SUBMIT_DIR, 'Hloz_M2_M3_Presentation.pptx')}")
