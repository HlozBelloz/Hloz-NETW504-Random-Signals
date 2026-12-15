"""
create_presentation.py
======================
NETW504 Random Signals and Noise - Milestones 2 & 3 Combined Defense Presentation
Team Name: Hloz

Generates a 14-slide, widescreen (16:9) PowerPoint deck:
  presentation/Hloz_M2_M3_Presentation.pptx
Every technical slide explicitly includes 4 structured pillars:
  1. Requirement & Definition
  2. How We Got It (exact steps & numbers)
  3. Exact Code Snippet (with Hloz_M3.ipynb Cell #)
  4. What If We Change a Number? (empirically verified sensitivity)
Plus embedded figures and timed speaker notes (total = 10:00).
"""

import os
import shutil
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from PIL import Image as PILImage

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(BASE_DIR)
M2_FIG_DIR = os.path.join(ROOT_DIR, "milestone 2", "figures")
M3_FIG_DIR = os.path.join(ROOT_DIR, "milestone3", "figures")
M3_SUBMIT_DIR = os.path.join(ROOT_DIR, "m3 submit")
FINAL_SUB_DIR = os.path.join(ROOT_DIR, "final submission")
OUT_PPTX = os.path.join(BASE_DIR, "Hloz_M2_M3_Presentation.pptx")

# Color Palette
NAVY = RGBColor(0x10, 0x2A, 0x43)        # Dominant dark
DEEP_BLUE = RGBColor(0x1A, 0x36, 0x5D)   # Primary header
ACCENT_BLUE = RGBColor(0x2B, 0x6C, 0xB0) # Blue accent
TEAL = RGBColor(0x0D, 0x94, 0x88)        # "How we got it" accent
AMBER = RGBColor(0xDD, 0x6B, 0x20)       # "What if" accent
AMBER_BG = RGBColor(0xFF, 0xFB, 0xEB)    # Soft warm tint for What-If box
CODE_BG = RGBColor(0x0F, 0x17, 0x2A)     # Dark slate for code blocks
CODE_FG = RGBColor(0xE2, 0xE8, 0xF0)     # Light code text
CODE_TAG = RGBColor(0x38, 0xBD, 0xF8)    # Cyan code header
ICE_BLUE = RGBColor(0xD9, 0xE8, 0xF5)    # Light highlight on dark
BG_LIGHT = RGBColor(0xF8, 0xFA, 0xFC)    # Slide background
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
TEXT_DARK = RGBColor(0x1E, 0x29, 0x3B)
TEXT_MUTED = RGBColor(0x64, 0x74, 0x8B)
CARD_BORDER = RGBColor(0xCB, 0xD5, 0xE1)
AMBER_BORDER = RGBColor(0xF6, 0xAD, 0x55)

FONT_HEAD = "Trebuchet MS"
FONT_BODY = "Calibri"
FONT_CODE = "Consolas"

TOTAL_SLIDES = 14

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK_LAYOUT = prs.slide_layouts[6]


def set_bg(slide, color):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


def add_header(slide, section_tag, title_text, slide_num, time_tag):
    set_bg(slide, BG_LIGHT)
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.10))
    bar.fill.solid()
    bar.fill.fore_color.rgb = NAVY
    bar.line.fill.background()

    tag_box = slide.shapes.add_textbox(Inches(0.55), Inches(0.20), Inches(7.5), Inches(0.28))
    tf_tag = tag_box.text_frame
    tf_tag.margin_left = tf_tag.margin_top = tf_tag.margin_right = tf_tag.margin_bottom = 0
    p_tag = tf_tag.paragraphs[0]
    p_tag.text = section_tag.upper()
    p_tag.font.name = FONT_HEAD
    p_tag.font.size = Pt(10.5)
    p_tag.font.bold = True
    p_tag.font.color.rgb = AMBER

    title_box = slide.shapes.add_textbox(Inches(0.55), Inches(0.45), Inches(12.2), Inches(0.55))
    tf_t = title_box.text_frame
    tf_t.word_wrap = True
    tf_t.margin_left = tf_t.margin_top = tf_t.margin_right = tf_t.margin_bottom = 0
    p_t = tf_t.paragraphs[0]
    p_t.text = title_text
    p_t.font.name = FONT_HEAD
    p_t.font.size = Pt(24)
    p_t.font.bold = True
    p_t.font.color.rgb = NAVY

    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(1.04), Inches(12.233), Inches(0.02))
    line.fill.solid()
    line.fill.fore_color.rgb = CARD_BORDER
    line.line.fill.background()

    foot_l = slide.shapes.add_textbox(Inches(0.55), Inches(7.12), Inches(7.5), Inches(0.28))
    p_fl = foot_l.text_frame.paragraphs[0]
    p_fl.text = "NETW504 Random Signals & Noise  |  Team Hloz  |  Milestones 2 & 3 Complete Defense Deck"
    p_fl.font.name = FONT_BODY
    p_fl.font.size = Pt(9.5)
    p_fl.font.color.rgb = TEXT_MUTED

    foot_r = slide.shapes.add_textbox(Inches(9.5), Inches(7.12), Inches(3.283), Inches(0.28))
    p_fr = foot_r.text_frame.paragraphs[0]
    p_fr.alignment = PP_ALIGN.RIGHT
    p_fr.text = f"{time_tag}   |   Slide {slide_num} / {TOTAL_SLIDES}"
    p_fr.font.name = FONT_BODY
    p_fr.font.size = Pt(9.5)
    p_fr.font.bold = True
    p_fr.font.color.rgb = ACCENT_BLUE


def add_info_box(slide, left, top, width, height, label, bullets, accent=ACCENT_BLUE, bg=WHITE, border=CARD_BORDER, font_size=11.5):
    box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    box.fill.solid()
    box.fill.fore_color.rgb = bg
    box.line.color.rgb = border
    box.line.width = Pt(0.75)

    strip = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(0.08), Inches(height))
    strip.fill.solid()
    strip.fill.fore_color.rgb = accent
    strip.line.fill.background()

    tb = slide.shapes.add_textbox(Inches(left + 0.16), Inches(top + 0.08), Inches(width - 0.24), Inches(height - 0.14))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.02)

    p0 = tf.paragraphs[0]
    p0.text = label.upper()
    p0.font.name = FONT_HEAD
    p0.font.size = Pt(10.5)
    p0.font.bold = True
    p0.font.color.rgb = accent
    p0.space_after = Pt(4)

    for b_prefix, b_text in bullets:
        p = tf.add_paragraph()
        p.space_after = Pt(3.5)
        r_dot = p.add_run()
        r_dot.text = "▪ "
        r_dot.font.name = FONT_BODY
        r_dot.font.size = Pt(font_size)
        r_dot.font.bold = True
        r_dot.font.color.rgb = accent
        if b_prefix:
            r1 = p.add_run()
            r1.text = b_prefix + " "
            r1.font.name = FONT_BODY
            r1.font.size = Pt(font_size)
            r1.font.bold = True
            r1.font.color.rgb = NAVY
        r2 = p.add_run()
        r2.text = b_text
        r2.font.name = FONT_BODY
        r2.font.size = Pt(font_size)
        r2.font.color.rgb = TEXT_DARK


def add_code_box(slide, left, top, width, height, label, code_lines, font_size=9.5):
    box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    box.fill.solid()
    box.fill.fore_color.rgb = CODE_BG
    box.line.color.rgb = DEEP_BLUE
    box.line.width = Pt(0.75)

    strip = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(0.08), Inches(height))
    strip.fill.solid()
    strip.fill.fore_color.rgb = CODE_TAG
    strip.line.fill.background()

    tb = slide.shapes.add_textbox(Inches(left + 0.16), Inches(top + 0.08), Inches(width - 0.24), Inches(height - 0.14))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.02)

    p0 = tf.paragraphs[0]
    p0.text = label.upper()
    p0.font.name = FONT_HEAD
    p0.font.size = Pt(9.5)
    p0.font.bold = True
    p0.font.color.rgb = CODE_TAG
    p0.space_after = Pt(4)

    for line in code_lines:
        p = tf.add_paragraph()
        p.text = line
        p.font.name = FONT_CODE
        p.font.size = Pt(font_size)
        p.font.color.rgb = CODE_FG
        p.space_after = Pt(1.5)


def add_image_fit(slide, img_path, left, top, max_w, max_h):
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
    frame = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x - 0.05), Inches(y - 0.05), Inches(w + 0.10), Inches(h + 0.10))
    frame.fill.solid()
    frame.fill.fore_color.rgb = WHITE
    frame.line.color.rgb = CARD_BORDER
    frame.line.width = Pt(0.75)
    slide.shapes.add_picture(img_path, Inches(x), Inches(y), width=Inches(w), height=Inches(h))


def add_stat_card(slide, left, top, width, height, big_num, label, sublabel, accent=ACCENT_BLUE):
    box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    box.fill.solid()
    box.fill.fore_color.rgb = WHITE
    box.line.color.rgb = CARD_BORDER
    box.line.width = Pt(0.75)
    strip = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(0.08), Inches(height))
    strip.fill.solid()
    strip.fill.fore_color.rgb = accent
    strip.line.fill.background()

    tb = slide.shapes.add_textbox(Inches(left + 0.18), Inches(top + 0.12), Inches(width - 0.28), Inches(height - 0.18))
    tf = tb.text_frame
    tf.word_wrap = True
    p1 = tf.paragraphs[0]
    p1.text = big_num
    p1.font.name = FONT_HEAD
    p1.font.size = Pt(28)
    p1.font.bold = True
    p1.font.color.rgb = accent

    p2 = tf.add_paragraph()
    p2.text = label
    p2.font.name = FONT_HEAD
    p2.font.size = Pt(13)
    p2.font.bold = True
    p2.font.color.rgb = NAVY

    p3 = tf.add_paragraph()
    p3.text = sublabel
    p3.font.name = FONT_BODY
    p3.font.size = Pt(10.5)
    p3.font.color.rgb = TEXT_MUTED


# ==============================================================================
# SLIDE 1: TITLE SLIDE (0:00 - 0:30)
# ==============================================================================
s1 = prs.slides.add_slide(BLANK_LAYOUT)
set_bg(s1, NAVY)

bar1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.75), Inches(1.2), Inches(0.12), Inches(5.0))
bar1.fill.solid()
bar1.fill.fore_color.rgb = AMBER
bar1.line.fill.background()

geo = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(10.25), Inches(0), Inches(3.083), Inches(7.5))
geo.fill.solid()
geo.fill.fore_color.rgb = DEEP_BLUE
geo.line.fill.background()

tb = s1.shapes.add_textbox(Inches(1.15), Inches(1.2), Inches(8.8), Inches(0.4))
p = tb.text_frame.paragraphs[0]
p.text = "NETW504 — RANDOM SIGNALS AND NOISE  |  FALL 2026"
p.font.name = FONT_HEAD
p.font.size = Pt(13.5)
p.font.bold = True
p.font.color.rgb = AMBER

tb2 = s1.shapes.add_textbox(Inches(1.15), Inches(1.75), Inches(8.9), Inches(2.2))
tf2 = tb2.text_frame
tf2.word_wrap = True
p2 = tf2.paragraphs[0]
p2.text = "Bank Customer Churn Prediction:\nBayesian Estimation, ML & PCA"
p2.font.name = FONT_HEAD
p2.font.size = Pt(38)
p2.font.bold = True
p2.font.color.rgb = WHITE

tb3 = s1.shapes.add_textbox(Inches(1.15), Inches(3.95), Inches(8.8), Inches(0.8))
tf3 = tb3.text_frame
tf3.word_wrap = True
p3 = tf3.paragraphs[0]
p3.text = "Complete 4-Pillar Defense Deck: Definitions, Derivations, Exact Code & What-If Sensitivity"
p3.font.name = FONT_BODY
p3.font.size = Pt(16.5)
p3.font.color.rgb = ICE_BLUE

tb4 = s1.shapes.add_textbox(Inches(1.15), Inches(4.95), Inches(8.8), Inches(1.5))
tf4 = tb4.text_frame
tf4.word_wrap = True
p4 = tf4.paragraphs[0]
p4.text = "Team Hloz   |   Instructor: Prof. Talal Elshabrawy"
p4.font.name = FONT_HEAD
p4.font.size = Pt(14.5)
p4.font.bold = True
p4.font.color.rgb = WHITE
p4.space_after = Pt(6)
p5 = tf4.add_paragraph()
p5.text = "Mazen Mohamed Hamdy Altelbany (64-12371)  •  Malak Sherif Mohamed (64-10784)\nSuhad Eyhab Rasheed (64-31506)  •  Sama Ismael Ahel (64-19880)"
p5.font.name = FONT_BODY
p5.font.size = Pt(12.5)
p5.font.color.rgb = ICE_BLUE

tb_r = s1.shapes.add_textbox(Inches(10.55), Inches(1.45), Inches(2.5), Inches(4.8))
tf_r = tb_r.text_frame
tf_r.word_wrap = True
pr_h = tf_r.paragraphs[0]
pr_h.text = "EVERY SLIDE ANSWERS:"
pr_h.font.name = FONT_HEAD
pr_h.font.size = Pt(11.5)
pr_h.font.bold = True
pr_h.font.color.rgb = AMBER
pr_h.space_after = Pt(10)

for idx, (num, lbl) in enumerate([
    ("01. Definition", "What the requirement means formally"),
    ("02. How We Got It", "Exact steps & real dataset numbers"),
    ("03. Exact Code", "Live snippet + Cell # from Hloz_M3.ipynb"),
    ("04. What If...?", "Real impact when you change a parameter")
]):
    p_a = tf_r.add_paragraph()
    p_a.text = num
    p_a.font.name = FONT_HEAD
    p_a.font.size = Pt(14.5)
    p_a.font.bold = True
    p_a.font.color.rgb = WHITE
    p_a.space_before = Pt(8 if idx > 0 else 0)
    p_b = tf_r.add_paragraph()
    p_b.text = lbl
    p_b.font.name = FONT_BODY
    p_b.font.size = Pt(11.5)
    p_b.font.color.rgb = ICE_BLUE

add_notes(s1, """[0:00 - 0:30 | 30 seconds]
Welcome everyone. We are Team Hloz presenting our combined Milestones 2 and 3 project for NETW504 Random Signals and Noise.
Every technical slide in this deck covers four things: the exact requirement definition, how we obtained our numbers, the exact Python code cell that produced them in Hloz_M3.ipynb, and what happens empirically if we change key numbers or hyperparameters.""")

# ==============================================================================
# SLIDE 2: END-TO-END ROADMAP (0:30 - 1:10)
# ==============================================================================
s2 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s2, "01  |  End-to-End Architecture", "How Milestone 1, Milestone 2 & Milestone 3 Connect", 2, "0:30 – 1:10")

add_stat_card(s2, 0.55, 1.25, 3.88, 1.38, "10,000 Rows", "Bank Customer Churn", "0 missing values, 0 duplicates; 3 ID columns dropped", ACCENT_BLUE)
add_stat_card(s2, 4.72, 1.25, 3.88, 1.38, "79.6% / 20.4%", "Target: Exited (4:1)", "Class 0 = Stayed (7,963) vs Class 1 = Churned (2,037)", AMBER)
add_stat_card(s2, 8.89, 1.25, 3.88, 1.38, "11 Features", "M2 & M3 Feature Space", "8 numerical + 3 one-hot indicators (low correlation)", TEAL)

add_info_box(s2, 0.55, 2.85, 3.88, 4.0, "Milestone 1 — EDA Foundation", [
    ("Distributions:", "CreditScore bell-shaped; Age right-skewed; Balance 36.2% zero-inflated; Salary uniform."),
    ("Correlation Finding:", "Most pairs near 0; strongest is Balance vs NumOfProducts = -0.304."),
    ("Why It Matters Later:", "Low correlation warns us in advance that 2D/3D PCA will lose most variance, and 4:1 imbalance means Accuracy will mislead.")
], accent=ACCENT_BLUE, font_size=11.5)

add_info_box(s2, 4.72, 2.85, 3.88, 4.0, "Milestone 2 — Bayes & ML (Cells 1–16)", [
    ("Direct Bayes:", "Empirical priors + Gaussian likelihoods coded from scratch with log-sum-exp (matches GaussianNB to 2e-15)."),
    ("Validation Tuning:", "Decision Tree (depth=8) & Logistic Regression (C=1.0) tuned strictly on 1,500 val samples."),
    ("Test Winner:", "Decision Tree wins (Macro F1 = 0.7696) by capturing non-linear interactions.")
], accent=TEAL, font_size=11.5)

add_info_box(s2, 8.89, 2.85, 3.88, 4.0, "Milestone 3 — PCA (Cells 17–21)", [
    ("Unsupervised Projection:", "2-comp (28.32% var) & 3-comp (40.15% var) PCA fitted on X_train only."),
    ("2D & 3D Plotly:", "Exact same 1,500 test records show heavy overlap between Stayed & Churned."),
    ("Result vs M2:", "Both GaussianNB (0.4434) & DT (0.5252 / 0.5023) drop because 60–72% variance is lost.")
], accent=AMBER, font_size=11.5)

add_notes(s2, """[0:30 - 1:10 | 40 seconds]
Our three milestones form one logical chain. Milestone 1 revealed 10,000 clean rows, a 4-to-1 class imbalance, and very low linear correlation between features. Milestone 2 used strict leakage-free preprocessing to implement Bayes' theorem from scratch and compare GaussianNB, Decision Tree, and Logistic Regression. Milestone 3 then tested 2D and 3D PCA on those exact splits, confirming that discarding 60 to 72% of variance hurts both classifiers.""")

# ==============================================================================
# SLIDE 3: M2 REQ 1A — STRATIFIED SPLITTING (1:10 - 1:55)
# ==============================================================================
s3 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s3, "02  |  M2 Requirement 1A — Splitting", "Stratified 70% / 15% / 15% Partitioning (Cell 2)", 3, "1:10 – 1:55")

add_info_box(s3, 0.55, 1.22, 5.95, 2.0, "1. Requirement & Definition", [
    ("M2 Requirement:", "Split into Train / Validation / Test (70% / 15% / 15%) using stratification; drop non-predictive IDs."),
    ("Stratification Defined:", "Sampling that forces every split to preserve the exact population class ratio (79.63% vs 20.37%)."),
    ("Role of Each Split:", "Train = learn parameters; Val = tune hyperparameters; Test = final untouched exam.")
], accent=ACCENT_BLUE, font_size=11.5)

add_info_box(s3, 0.55, 3.38, 5.95, 1.65, "2. How We Got It (Exact Counts)", [
    ("Dropped IDs:", "Removed RowNumber, CustomerId, Surname (Cell 1) → 10 predictive features + Exited."),
    ("Two-Stage Split:", "70% Train (7,000: 5,574 / 1,426) | 15% Val (1,500: 1,194 / 306) | 15% Test (1,500: 1,195 / 305)."),
    ("Verified Churn Rate:", "Train 20.37%, Val 20.40%, Test 20.33% — identical across all splits.")
], accent=TEAL, font_size=11.5)

add_info_box(s3, 0.55, 5.18, 5.95, 1.8, "4. What If We Change a Number?", [
    ("Remove stratify=y:", "Val/Test churn rate drifts randomly (e.g., 17% or 23%), skewing priors and F1 metrics."),
    ("Change test_size=0.30 → 0.50:", "Only 5,000 training rows remain → noisier Gaussian μ/σ² and weaker Decision Tree splits."),
    ("Change random_state=42 → 99:", "Different rows enter Train/Test; metrics shift slightly (~±1%) but ranking stays identical.")
], accent=AMBER, bg=AMBER_BG, border=AMBER_BORDER, font_size=11.3)

add_code_box(s3, 6.72, 1.22, 6.06, 2.85, "3. Exact Code — Hloz_M3.ipynb (Cells 1 & 2)", [
    "# Cell 1: Drop database keys so models don't memorize IDs",
    "df = df_raw.drop(columns=['RowNumber', 'CustomerId', 'Surname'])",
    "X, y = df[feature_columns].copy(), df['Exited'].copy()",
    "",
    "# Cell 2: Stage 1 -> 70% Train vs 30% Holdout",
    "X_train_raw, X_temp_raw, y_train, y_temp = train_test_split(",
    "    X, y, test_size=0.30, random_state=42, stratify=y)",
    "",
    "# Stage 2 -> Split 30% Holdout 50/50 -> 15% Val, 15% Test",
    "X_val_raw, X_test_raw, y_val, y_test = train_test_split(",
    "    X_temp_raw, y_temp, test_size=0.50, random_state=42,",
    "    stratify=y_temp)"
], font_size=9.3)

add_image_fit(s3, os.path.join(M2_FIG_DIR, "fig1_splits_and_priors.png"), 6.72, 4.22, 6.06, 2.76)

add_notes(s3, """[1:10 - 1:55 | 45 seconds]
First requirement: stratified 70/15/15 splitting. Because train_test_split only creates two sets, Cell 2 splits 70/30 first and then splits the 30% holdout 50/50, using stratify=y at both stages. That yields 7,000 train, 1,500 val, and 1,500 test samples—all with ~20.37% churn. If you removed stratify=y, minority counts would drift randomly; if you increased test_size to 0.50, training would shrink to 5,000 rows and hurt variance estimation.""")

# ==============================================================================
# SLIDE 4: M2 REQ 1B — LEAKAGE-FREE PREPROCESSING (1:55 - 2:40)
# ==============================================================================
s4 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s4, "03  |  M2 Requirement 1B — Preprocessing", "Fit-on-Train-Only Imputation, Encoding & Scaling (Cell 3)", 4, "1:55 – 2:40")

add_info_box(s4, 0.55, 1.22, 5.95, 2.05, "1. Requirement & Definition", [
    ("M2 Requirement:", "Fit missing-value imputation, categorical encoding, and scaling on TRAINING DATA ONLY; transform Val & Test."),
    ("Data Leakage Defined:", "When test/val statistics (mean μ, std σ, median, categories) contaminate training parameters, inflating accuracy."),
    ("StandardScaler Defined:", "z = (x − μ_train) / σ_train → centers each numerical feature at μ=0, σ=1.")
], accent=ACCENT_BLUE, font_size=11.5)

add_info_box(s4, 0.55, 3.42, 5.95, 1.62, "2. How We Got It (11 Final Features)", [
    ("Numerical Pipeline (8):", "SimpleImputer(median) → StandardScaler fitted strictly via preprocessor.fit(X_train_raw)."),
    ("Categorical Pipeline (2→3):", "SimpleImputer(most_frequent) → OneHotEncoder(drop='first'): Geography_Germany, Geography_Spain, Gender_Male."),
    ("Baseline References:", "France (0,0) and Female (0) are implicitly represented by zeros.")
], accent=TEAL, font_size=11.5)

add_info_box(s4, 0.55, 5.18, 5.95, 1.8, "4. What If We Change a Number / Setting?", [
    ("Fit before splitting:", "Data leakage! Test μ/σ leak into training scaling → artificially optimistic scores."),
    ("Remove drop='first':", "Dummy variable trap: France + Germany + Spain = 1 (perfect collinearity, singular covariance)."),
    ("Skip StandardScaler:", "Logistic Regression struggles to converge, and PCA becomes 100% dominated by Balance & Salary!")
], accent=AMBER, bg=AMBER_BG, border=AMBER_BORDER, font_size=11.3)

add_code_box(s4, 6.72, 1.22, 6.06, 5.76, "3. Exact Code — Hloz_M3.ipynb (Cell 3)", [
    "# Numerical: Median Imputer + StandardScaler (z = (x - mu)/sigma)",
    "numerical_pipeline = Pipeline(steps=[",
    "    ('imputer', SimpleImputer(strategy='median')),",
    "    ('scaler',  StandardScaler())",
    "])",
    "",
    "# Categorical: Mode Imputer + OneHotEncoder (drop='first')",
    "categorical_pipeline = Pipeline(steps=[",
    "    ('imputer', SimpleImputer(strategy='most_frequent')),",
    "    ('ohe', OneHotEncoder(drop='first', sparse_output=False,",
    "                          handle_unknown='ignore'))",
    "])",
    "",
    "preprocessor = ColumnTransformer(transformers=[",
    "    ('num', numerical_pipeline, numeric_cols),",
    "    ('cat', categorical_pipeline, categorical_cols)",
    "])",
    "",
    "# CRITICAL: FIT STRICTLY ON TRAINING DATA ONLY!",
    "preprocessor.fit(X_train_raw)",
    "",
    "# Apply fitted training statistics to all 3 splits",
    "X_train = preprocessor.transform(X_train_raw) # (7000, 11)",
    "X_val   = preprocessor.transform(X_val_raw)   # (1500, 11)",
    "X_test  = preprocessor.transform(X_test_raw)  # (1500, 11)"
], font_size=9.5)

add_notes(s4, """[1:55 - 2:40 | 45 seconds]
In Cell 3, we combine median imputation and StandardScaler for the 8 numerical columns with mode imputation and OneHotEncoder(drop='first') for Geography and Gender. Crucially, preprocessor.fit() is called ONLY on X_train_raw; Val and Test only receive .transform(). If we removed drop='first', the three geography dummies would sum to 1 (dummy variable trap). And if we skipped StandardScaler, Logistic Regression convergence and Milestone 3's PCA would break completely.""")

# ==============================================================================
# SLIDE 5: M2 REQ 2A — EMPIRICAL PRIORS & REBALANCING (2:40 - 3:25)
# ==============================================================================
s5 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s5, "04  |  M2 Requirement 2A — Priors & Parameters", "Empirical Priors, Gaussian Parameters & Rebalancing (Cells 4–5)", 5, "2:40 – 3:25")

add_info_box(s5, 0.55, 1.22, 5.95, 1.9, "1. Requirement & Definition", [
    ("M2 Requirement:", "Calculate empirical class priors P(Y=k) from original training counts, report imbalance, and discuss rebalancing effect."),
    ("Prior P(Y=k) Defined:", "Baseline probability of class k BEFORE observing any customer features: N_train,k / N_train."),
    ("Variance Smoothing ε:", "Tiny constant added to σ²_kj so 1/√(2πσ²) never divides by zero.")
], accent=ACCENT_BLUE, font_size=11.5)

add_info_box(s5, 0.55, 3.26, 5.95, 1.72, "2. How We Got It (From 7,000 Train Rows)", [
    ("Class 0 (Stayed):", "5,574 / 7,000 = 0.7963 (79.63%)."),
    ("Class 1 (Churned):", "1,426 / 7,000 = 0.2037 (20.37%) → 3.91 : 1 imbalance ratio."),
    ("Likelihood Params:", "Computed 11-dim mean vector μ_k and variance σ²_k + ε (ε = 10⁻⁹ · max(var(X_train))) for each class k ∈ {0, 1}.")
], accent=TEAL, font_size=11.5)

add_info_box(s5, 0.55, 5.12, 5.95, 1.86, "4. What If We Change a Number? (Empirical Test!)", [
    ("Rebalance to 50/50 (SMOTE / priors=[0.5,0.5]):", "Churn Recall jumps 35.1% → 68.2%, BUT Precision crashes 62.2% → 39.2% & Accuracy drops 82.5% → 72.0% (flood of False Positives!)."),
    ("Set var_smoothing = 0:", "Any constant feature in a class gives σ²=0 → division by zero / NaN posteriors."),
    ("Set var_smoothing = 1.0 (huge):", "Flattens all Gaussian curves → likelihoods lose contrast and prior dominates.")
], accent=AMBER, bg=AMBER_BG, border=AMBER_BORDER, font_size=11.2)

add_code_box(s5, 6.72, 1.22, 6.06, 5.76, "3. Exact Code — Hloz_M3.ipynb (Cells 4 & 5)", [
    "# Cell 4: Empirical Class Priors from Training Counts ONLY",
    "N_train   = len(y_train)         # 7,000",
    "N_class_0 = (y_train == 0).sum() # 5,574",
    "N_class_1 = (y_train == 1).sum() # 1,426",
    "prior_0   = N_class_0 / N_train  # 0.7963",
    "prior_1   = N_class_1 / N_train  # 0.2037",
    "priors    = {0: prior_0, 1: prior_1}",
    "",
    "# Cell 5: Class-Conditional Gaussian Mean & Variance",
    "global_var_max = np.max(np.var(X_train, axis=0))",
    "var_smoothing  = 1e-9 * global_var_max  # Matches sklearn",
    "",
    "means, variances = {}, {}",
    "for k in [0, 1]:",
    "    X_k = X_train[y_train.values == k]",
    "    means[k]     = np.mean(X_k, axis=0)",
    "    variances[k] = np.var(X_k, axis=0) + var_smoothing",
    "",
    "# Bayes Prior Recalibration Formula (if SMOTE were used):",
    "# P_true(Y=k|X) ∝ P_model(Y=k|X) * [P_true(Y=k) / P_train(Y=k)]"
], font_size=9.5)

add_notes(s5, """[2:40 - 3:25 | 45 seconds]
Cells 4 and 5 extract the empirical priors (79.63% Stayed, 20.37% Churned) and the per-class means and smoothed variances strictly from X_train.
What if we rebalanced the training set to 50/50 using SMOTE? We tested it empirically on our exact test set: Churn Recall jumps from 35.1% to 68.2%, but Precision plunges from 62.2% to 39.2% and Accuracy drops from 82.5% to 72.0% because the real-world churn rate is still 20%. Without Bayes prior recalibration, a rebalanced model generates excessive false alarms.""")

# ==============================================================================
# SLIDE 6: M2 REQ 2B — DIRECT BAYES & LOG-SUM-EXP (3:25 - 4:10)
# ==============================================================================
s6 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s6, "05  |  M2 Requirement 2B — Direct Bayes", "Bayes' Theorem from Scratch & Log-Sum-Exp Stability (Cells 6–7)", 6, "3:25 – 4:10")

add_info_box(s6, 0.55, 1.22, 5.95, 1.95, "1. Requirement & Definition", [
    ("M2 Requirement:", "Compute P(Y=k | X=x_i) for EVERY class & sample directly via Bayes' Theorem (no trained classifier); rows must sum to 1."),
    ("Bayes Formula:", "score_k(x) = P(Y=k) × ∏_j p(x_j | Y=k)  ;  P(Y=k | x) = score_k(x) / Σ_c score_c(x)."),
    ("MAP Rule Defined:", "Predict class Ŷ = argmax_k P(Y=k | x) (equivalent to P(Y=1|x) ≥ 0.5 in binary).")
], accent=ACCENT_BLUE, font_size=11.4)

add_info_box(s6, 0.55, 3.30, 5.95, 1.65, "2. How We Got It (10,000 Verified Rows)", [
    ("Log-Space Sum:", "Converted product of 11 Gaussian densities into sum of log-densities + log P(Y=k)."),
    ("Stable Softmax:", "Subtracted max(log_scores) per row before exp(), then divided by row sum."),
    ("Exported Table:", "Asserted np.allclose(sum, 1.0) and saved all 10,000 rows to Hloz_M2_Bayesian_Posteriors.csv.")
], accent=TEAL, font_size=11.5)

add_info_box(s6, 0.55, 5.10, 5.95, 1.88, "4. What If We Change a Number? (Empirical Test!)", [
    ("Multiply raw densities (no logs):", "11 small floats underflow to 0.0 → 0.0 / 0.0 produces NaN probabilities!"),
    ("Lower threshold 0.5 → 0.3:", "Churn Recall jumps 35.1% → 54.1% & Macro F1 rises 0.6722 → 0.6826 (Prec drops 62.2% → 47.1%)."),
    ("Raise threshold 0.5 → 0.7:", "Precision jumps 62.2% → 84.9%, but Recall collapses 35.1% → 18.4% (Macro F1 = 0.6017).")
], accent=AMBER, bg=AMBER_BG, border=AMBER_BORDER, font_size=11.2)

add_code_box(s6, 6.72, 1.22, 6.06, 5.76, "3. Exact Code — Hloz_M3.ipynb (Cell 6)", [
    "def calculate_gaussian_log_density(x, mu, var):",
    "    # log N(x | mu, var) = -0.5*log(2*pi*var) - (x-mu)^2/(2*var)",
    "    return -0.5*np.log(2.0*np.pi*var) - 0.5*((x - mu)**2)/var",
    "",
    "def compute_bayesian_posteriors(X_matrix):",
    "    log_scores = np.zeros((X_matrix.shape[0], 2))",
    "    for k in [0, 1]:",
    "        log_liks = calculate_gaussian_log_density(",
    "            X_matrix, means[k], variances[k])",
    "        log_scores[:, k] = np.log(priors[k]) + np.sum(log_liks, axis=1)",
    "",
    "    # Stable Softmax (Log-Sum-Exp trick prevents underflow)",
    "    max_log    = np.max(log_scores, axis=1, keepdims=True)",
    "    exp_scores = np.exp(log_scores - max_log)",
    "    posteriors = exp_scores / np.sum(exp_scores, axis=1, keepdims=True)",
    "    predictions = np.argmax(posteriors, axis=1)  # MAP decision",
    "    return posteriors, predictions",
    "",
    "post_test, preds_test = compute_bayesian_posteriors(X_test)",
    "assert np.allclose(np.sum(post_test, axis=1), 1.0) # Verified!"
], font_size=9.3)

add_notes(s6, """[3:25 - 4:10 | 45 seconds]
Cell 6 implements Bayes' Theorem completely from scratch. Notice the two-step numerical trick: we sum log Gaussian densities instead of multiplying raw densities (which would underflow to 0/0 = NaN), and we subtract max_log before exponentiating.
And what if the bank changes the classification threshold from 0.5? Lowering it to 0.3 increases churn recall from 35.1% to 54.1% and slightly raises Macro F1 to 0.6826, trading off precision (47.1%). Raising it to 0.7 pushes precision to 84.9% but misses over 81% of churners.""")

# ==============================================================================
# SLIDE 7: M2 REQ 2C — WORKED BAYES EXAMPLE (4:10 - 5:00)
# ==============================================================================
s7 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s7, "06  |  M2 Requirement 2C — Worked Calculation", "Tracing How Feature Evidence Flips the Prior: Customer 5750 (Cell 9)", 7, "4:10 – 5:00")

add_info_box(s7, 0.55, 1.22, 5.85, 1.65, "1. Requirement & Definition", [
    ("M2 Requirement:", "Show ≥20 test samples across classes + 1 full worked Bayes calculation explaining how features update priors."),
    ("Likelihood Ratio (LR_j):", "LR_j = p(x_j | Y=1) / p(x_j | Y=0). LR > 1 multiplies churn odds up; LR < 1 pulls toward Stay.")
], accent=ACCENT_BLUE, font_size=11.3)

add_info_box(s7, 0.55, 2.98, 5.85, 2.02, "2. How We Got It (Customer 5750 — Actual: Churned)", [
    ("Prior Odds:", "P(Y=0)=79.63%, P(Y=1)=20.37% → prior odds = 0.256 (strongly favors Stay)."),
    ("Key Churn Drivers:", "NumOfProducts=3 (LR=6.50), Germany (LR=2.56), Inactive=0 (LR=1.43), Balance=$135.8k (LR=1.32)."),
    ("Log-Score Update:", "log_score_0 = -19.4881 vs log_score_1 = -17.8576 (Δ = +1.6305)."),
    ("Posterior Result:", "P(Y=0|X) = 16.39%  →  P(Y=1|X) = 83.61%  (MAP = 1, Correct!).")
], accent=TEAL, font_size=11.2)

add_info_box(s7, 0.55, 5.12, 5.85, 1.86, "4. What If We Change a Feature Value on Sample 5750?", [
    ("Change NumOfProducts 3 → 2:", "LR flips from 6.50 down to <0.5! Churn posterior drops below 30% → prediction flips to Stay (0)."),
    ("Change Geography Germany → France:", "Removes the 2.56× churn multiplier → P(Y=1|X) drops from 83.6% toward ~66%."),
    ("Change IsActiveMember 0 → 1:", "Turns a 1.43× churn pull into a stay pull → reduces churn confidence noticeably.")
], accent=AMBER, bg=AMBER_BG, border=AMBER_BORDER, font_size=11.2)

add_code_box(s7, 6.62, 1.22, 6.16, 2.35, "3. Exact Code — Hloz_M3.ipynb (Cell 9)", [
    "lik0 = (1/np.sqrt(2*np.pi*v0))*np.exp(-0.5*((x_j-m0)**2)/v0)",
    "lik1 = (1/np.sqrt(2*np.pi*v1))*np.exp(-0.5*((x_j-m1)**2)/v1)",
    "lr   = lik1 / (lik0 + 1e-12)  # LR > 1 pulls to Churn",
    "log_s0 = np.log(prior_0) + np.sum(log_liks_0) # -19.4881",
    "log_s1 = np.log(prior_1) + np.sum(log_liks_1) # -17.8576",
    "final_p1 = 1 / (1 + np.exp(log_s0 - log_s1))  # 0.8361"
], font_size=9.2)

add_image_fit(s7, os.path.join(M2_FIG_DIR, "fig3_worked_example_likelihoods.png"), 6.62, 3.70, 6.16, 3.28)

add_notes(s7, """[4:10 - 5:00 | 50 seconds]
In Cell 9 we trace Test Customer 5750 step by step. Before looking at features, the prior odds favor staying 4 to 1. The chart on the right plots log(LR_j) for every feature. Three features overwhelm the prior: NumOfProducts = 3 (LR 6.50), Germany (LR 2.56), and Inactive (LR 1.43), driving the posterior churn probability from 20.37% up to 83.61%. If this same customer had 2 products instead of 3, that single change removes the 6.5x multiplier and flips the prediction back to Stay.""")

# ==============================================================================
# SLIDE 8: M2 REQ 3 — GAUSSIAN NB & CONDITIONAL INDEPENDENCE (5:00 - 5:45)
# ==============================================================================
s8 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s8, "07  |  M2 Requirement 3 — Naive Bayes", "GaussianNB, Equivalence Proof & Conditional Independence (Cells 10–11)", 8, "5:00 – 5:45")

add_info_box(s8, 0.55, 1.22, 5.55, 1.85, "1. Requirement & Definition", [
    ("M2 Requirement:", "Train an appropriate Naive Bayes variant, justify it, explain conditional independence, and plot probabilities for the SAME 20 test samples."),
    ("Conditional Independence:", "Assumes p(x_1,…,x_D | Y) = ∏_j p(x_j | Y) — features are independent given the class label.")
], accent=ACCENT_BLUE, font_size=11.3)

add_info_box(s8, 0.55, 3.18, 5.55, 1.78, "2. How We Got It & Exact Verification", [
    ("Why GaussianNB?", "Our 8 numerical features are standardized continuous values; Gaussian densities preserve magnitude (unlike BernoulliNB)."),
    ("Verification Proof:", "Max absolute difference vs Cell 6 scratch Bayes across all 1,500 test rows = 2.00 × 10⁻¹⁵ (exact identity!)."),
    ("20-Sample Plot:", "Class 0 samples sit cleanly >0.73; moderate Class 1 samples lag below 0.5 due to the 80% prior.")
], accent=TEAL, font_size=11.2)

add_info_box(s8, 0.55, 5.08, 5.55, 1.90, "4. What If We Change a Setting / Assumption?", [
    ("Stronger Feature Correlation:", "Balance & NumOfProducts (-0.304) violate independence → NB double-counts evidence, pushing posteriors toward extreme 0 or 1."),
    ("Switch to BernoulliNB:", "Binarizes continuous Age/Balance/CreditScore into 0/1 → throws away magnitude and drops F1."),
    ("Switch to MultinomialNB:", "Crashes with ValueError! StandardScaler produces negative z-scores, which MultinomialNB rejects.")
], accent=AMBER, bg=AMBER_BG, border=AMBER_BORDER, font_size=11.1)

add_code_box(s8, 6.32, 1.22, 6.46, 1.95, "3. Exact Code — Hloz_M3.ipynb (Cell 10)", [
    "gnb_model = GaussianNB()",
    "gnb_model.fit(X_train, y_train)",
    "gnb_test_probs = gnb_model.predict_proba(X_test)",
    "gnb_test_preds = gnb_model.predict(X_test)",
    "max_diff = np.max(np.abs(post_test - gnb_test_probs)) # 2.00e-15"
], font_size=9.3)

add_image_fit(s8, os.path.join(M2_FIG_DIR, "fig2_20_samples_probabilities.png"), 6.32, 3.30, 6.46, 3.68)

add_notes(s8, """[5:00 - 5:45 | 45 seconds]
Cell 10 trains scikit-learn's GaussianNB and proves our manual scratch code matches it to 2e-15 across all 1,500 test rows. Why GaussianNB? Because continuous standardized features fit Gaussian densities—MultinomialNB would actually crash on negative z-scores, and BernoulliNB would binarize away continuous values. Where is conditional independence violated? Balance and NumOfProducts correlate at -0.304, so Naive Bayes double-counts correlated evidence, making probabilities slightly extreme while preserving argmax ranking.""")

# ==============================================================================
# SLIDE 9: M2 REQ 4A — DECISION TREE & DEPTH TUNING (5:45 - 6:30)
# ==============================================================================
s9 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s9, "08  |  M2 Requirement 4A — Decision Tree", "Gini Impurity Splitting & Validation Depth Tuning (Cell 12)", 9, "5:45 – 6:30")

add_info_box(s9, 0.55, 1.22, 5.85, 1.85, "1. Requirement & Definition", [
    ("M2 Requirement:", "Train a Decision Tree on the same split, explain how it predicts, report main settings, and select hyperparameters on Validation."),
    ("How It Predicts:", "Recursively splits features into axis-aligned regions minimizing Gini Impurity: Gini(D) = 1 − Σ p_k². Leaves vote by majority class.")
], accent=ACCENT_BLUE, font_size=11.3)

add_info_box(s9, 0.55, 3.18, 5.85, 1.78, "2. How We Got It (Validation Model Selection)", [
    ("Fixed Guards:", "min_samples_split=20, min_samples_leaf=10, random_state=42."),
    ("Depth Sweep:", "Tested max_depth ∈ {2, 3, 4, 5, 6, 7, 8, 10, 12, 15} on Validation Set using Macro F1."),
    ("Optimal Choice:", "max_depth = 8 peaked at Validation Macro F1 = 0.7417 (Test Macro F1 = 0.7696 — overall winner!).")
], accent=TEAL, font_size=11.2)

add_info_box(s9, 0.55, 5.08, 5.85, 1.90, "4. What If We Change max_depth or Leaf Size? (Empirical!)", [
    ("Lower max_depth 8 → 3:", "Underfits! Cannot capture multi-feature interactions → Val F1 drops 0.7417 → 0.6402 (Test F1 = 0.6567)."),
    ("Raise max_depth 8 → 15:", "Overfits! Train F1 climbs to 0.8146, but Val F1 drops to 0.7226 & Test F1 falls to 0.7283."),
    ("Set min_samples_leaf = 1:", "Unconstrained leaves memorize single-customer noise → severe variance spike.")
], accent=AMBER, bg=AMBER_BG, border=AMBER_BORDER, font_size=11.1)

add_code_box(s9, 6.62, 1.22, 6.16, 2.55, "3. Exact Code — Hloz_M3.ipynb (Cell 12)", [
    "depth_candidates = [2, 3, 4, 5, 6, 7, 8, 10, 12, 15]",
    "for d in depth_candidates:",
    "    dt = DecisionTreeClassifier(max_depth=d,",
    "        min_samples_split=20, min_samples_leaf=10, random_state=42)",
    "    dt.fit(X_train, y_train)",
    "    val_f1.append(f1_score(y_val, dt.predict(X_val), average='macro'))",
    "best_tree_depth = depth_candidates[np.argmax(val_f1)]  # -> 8"
], font_size=9.2)

add_image_fit(s9, os.path.join(M2_FIG_DIR, "fig4_validation_tuning.png"), 6.62, 3.90, 6.16, 3.08)

add_notes(s9, """[5:45 - 6:30 | 45 seconds]
Cell 12 trains our Decision Tree by sweeping max_depth from 2 to 15 on the validation set. At every node, CART minimizes Gini Impurity. Look at the sensitivity numbers: at depth 3 it underfits (Test F1 drops to 0.6567); at depth 15 it memorizes training data (Train F1 jumps to 0.8146 while Test F1 falls to 0.7283). Depth 8 hits the bias-variance sweet spot at 0.7417 validation Macro F1 and 0.7696 on the untouched test set.""")

# ==============================================================================
# SLIDE 10: M2 REQ 4B — LOGISTIC REGRESSION & C TUNING (6:30 - 7:10)
# ==============================================================================
s10 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s10, "09  |  M2 Requirement 4B — Logistic Regression", "Sigmoid Linear Boundary & L2 Regularization Tuning (Cell 13)", 10, "6:30 – 7:10")

add_info_box(s10, 0.55, 1.22, 5.85, 1.95, "1. Requirement & Definition", [
    ("M2 Requirement:", "Train Logistic Regression on the same split, explain prediction mechanism, and report settings."),
    ("How It Predicts:", "Computes linear log-odds z = w_0 + Σ w_j x_j, then applies sigmoid σ(z) = 1 / (1 + e⁻ᶻ) ∈ [0, 1]; predicts 1 if σ(z) ≥ 0.5."),
    ("Parameter C Defined:", "Inverse L2 regularization strength (C = 1 / λ). Smaller C = stronger weight penalty.")
], accent=ACCENT_BLUE, font_size=11.3)

add_info_box(s10, 0.55, 3.28, 5.85, 1.72, "2. How We Got It (Validation Tuning)", [
    ("Solver & Penalty:", "penalty='l2', solver='lbfgs', max_iter=1000, random_state=42."),
    ("C Sweep:", "Tested C ∈ {0.001, 0.01, 0.1, 1.0, 10.0, 100.0} on Validation Macro F1."),
    ("Optimal Choice:", "C = 1.0 peaked at Val Macro F1 = 0.5904 (Test Acc = 81.53%, Macro F1 = 0.6013, Churn Rec = 20.3%).")
], accent=TEAL, font_size=11.2)

add_info_box(s10, 0.55, 5.12, 5.85, 1.86, "4. What If We Change C or class_weight? (Empirical!)", [
    ("Shrink C 1.0 → 0.001:", "Extreme L2 penalty crushes weights w_j → 0! Churn Recall collapses to 0.98% (Test Macro F1 = 0.4536)."),
    ("Raise C 1.0 → 100.0:", "Almost zero regularization; with 7,000 rows & 11 features it plateaus cleanly at Test F1 = 0.6013."),
    ("Why Still Weak vs Tree?", "Even unregularized, one linear hyperplane cannot carve out non-linear churn pockets (Age × Products × Germany).")
], accent=AMBER, bg=AMBER_BG, border=AMBER_BORDER, font_size=11.1)

add_code_box(s10, 6.62, 1.22, 6.16, 2.55, "3. Exact Code — Hloz_M3.ipynb (Cell 13)", [
    "C_candidates = [0.001, 0.01, 0.1, 1.0, 10.0, 100.0]",
    "for c_val in C_candidates:",
    "    lr = LogisticRegression(C=c_val, max_iter=1000, random_state=42)",
    "    lr.fit(X_train, y_train)",
    "    lr_val_f1.append(f1_score(y_val, lr.predict(X_val), average='macro'))",
    "best_lr_C = C_candidates[np.argmax(lr_val_f1)]  # -> 1.0",
    "best_lr_model = LogisticRegression(C=1.0, max_iter=1000).fit(X_train, y_train)"
], font_size=9.2)

add_image_fit(s10, os.path.join(M2_FIG_DIR, "fig6_model_comparison.png"), 6.62, 3.90, 6.16, 3.08)

add_notes(s10, """[6:30 - 7:10 | 40 seconds]
Cell 13 tunes Logistic Regression's inverse regularization parameter C on validation data. Remember C = 1/lambda: when we drop C to 0.001, heavy L2 regularization crushes feature weights toward zero and churn recall collapses to under 1% (Macro F1 = 0.4536). At C = 1.0 it stabilizes at 0.6013 Macro F1—still behind Naive Bayes and Decision Tree because churn depends on non-linear feature combinations that a single straight hyperplane cannot separate.""")

# ==============================================================================
# SLIDE 11: M2 REQ 5 — EVALUATION, CONFUSION MATRICES & IMBALANCE (7:10 - 7:55)
# ==============================================================================
s11 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s11, "10  |  M2 Requirement 5 — Evaluation", "Untouched Test Comparison & Imbalance Trap (Cells 14–15)", 11, "7:10 – 7:55")

add_info_box(s11, 0.55, 1.22, 5.75, 1.95, "1. Requirement & Metric Definitions", [
    ("M2 Requirement:", "Compare Accuracy, Macro Precision, Macro Recall, Macro F1 in one table + labeled confusion matrix per model on untouched Test."),
    ("Macro Averaging:", "Macro F1 = (F1_Class0 + F1_Class1) / 2 — weights Stayed (79.7%) and Churned (20.3%) EQUALLY!"),
    ("Confusion Matrix:", "TN (Stayed OK), FP (False Alarm), FN (Missed Churner — costly!), TP (Caught Churner).")
], accent=ACCENT_BLUE, font_size=11.2)

add_info_box(s11, 0.55, 3.28, 5.75, 1.72, "2. How We Got It (1,500 Untouched Test Samples)", [
    ("Decision Tree (depth=8):", "Acc 86.73% | Macro F1 0.7696 | Churn F1 0.6195 (162 TP, 143 FN — Best!)."),
    ("GaussianNB / Scratch Bayes:", "Acc 82.47% | Macro F1 0.6722 | Churn F1 0.4486 (107 TP, 198 FN)."),
    ("Logistic Regression (C=1.0):", "Acc 81.53% | Macro F1 0.6013 | Churn F1 0.3092 (62 TP, 243 FN — misses 79.7%!).")
], accent=TEAL, font_size=11.2)

add_info_box(s11, 0.55, 5.12, 5.75, 1.86, "4. What If We Judged by Accuracy Alone?", [
    ("Dummy All-0 Model:", "Predicts Stayed for all 1,500 rows → gets 79.67% Accuracy with 0.00% Churn Recall (Macro F1 = 0.4434)!"),
    ("Hidden Failure:", "Logistic Regression's 81.53% looks close to Decision Tree's 86.73%, yet DT catches 2.6× more churners (162 vs 62)."),
    ("Tuning on Test Set:", "Forbidden! Would overfit the evaluation benchmark and yield dishonest scores.")
], accent=AMBER, bg=AMBER_BG, border=AMBER_BORDER, font_size=11.1)

add_code_box(s11, 6.52, 1.22, 6.26, 1.92, "3. Exact Code — Hloz_M3.ipynb (Cells 14 & 15)", [
    "acc  = accuracy_score(y_test, preds)",
    "f1_m = f1_score(y_test, preds, average='macro', zero_division=0)",
    "f1_1 = f1_score(y_test, preds, pos_label=1)",
    "cm   = confusion_matrix(y_test, preds)  # 2x2 counts + row %"
], font_size=9.2)

add_image_fit(s11, os.path.join(M2_FIG_DIR, "fig5_confusion_matrices.png"), 6.52, 3.26, 6.26, 3.72)

add_notes(s11, """[7:10 - 7:55 | 45 seconds]
Cells 14 and 15 evaluate all four models on the untouched 1,500-sample test set. Look closely at why Macro F1 is mandatory: predicting zero for everyone gives 79.67% accuracy while catching zero churners! Decision Tree catches 162 out of 305 churners (53.1% recall, 0.7696 Macro F1), GaussianNB catches 107 (35.1%, 0.6722 Macro F1), and Logistic Regression misses 243 churners—an 80% false negative rate hidden behind 81.5% accuracy.""")

# ==============================================================================
# SLIDE 12: M3 REQ 1 & 2 — PCA SETUP & 2D/3D VISUALIZATION (7:55 - 8:45)
# ==============================================================================
s12 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s12, "11  |  M3 Requirements 1 & 2 — PCA", "Unsupervised PCA Fit & 2D / Interactive 3D Plots (Cells 17–19)", 12, "7:55 – 8:45")

add_info_box(s12, 0.55, 1.22, 5.75, 1.85, "1. Requirement & Definition", [
    ("M3 Requirement:", "Reuse M2 preprocessed splits; fit 2-comp & 3-comp PCA on X_train ONLY (no y_train); plot 2D scatter + rotatable 3D Plotly on same records."),
    ("PCA Defined:", "Unsupervised orthogonal linear projection onto eigenvectors of the training covariance matrix maximizing retained variance.")
], accent=ACCENT_BLUE, font_size=11.2)

add_info_box(s12, 0.55, 3.18, 5.75, 1.72, "2. How We Got It (Explained Variance & Overlap)", [
    ("2-Component PCA:", "PC1 = 15.52%, PC2 = 12.79% → Total = 28.32% retained (71.68% discarded!)."),
    ("3-Component PCA:", "Adds PC3 = 11.83% → Total = 40.15% retained (59.85% discarded!)."),
    ("Visual Finding:", "Using the exact same 1,500 test points in both plots, blue Stayed and orange Churned clouds overlap heavily.")
], accent=TEAL, font_size=11.2)

add_info_box(s12, 0.55, 5.02, 5.75, 1.96, "4. What If We Change PCA Setup? (Empirical!)", [
    ("Skip StandardScaler before PCA:", "Unscaled PC1 = 54.14%, PC2 = 45.86% (100% in 2 axes!) — raw Balance ($250k) & Salary ($200k) completely drown out Age & Products!"),
    ("Fit PCA on all 10,000 rows:", "Data leakage! Test covariance structure leaks into training eigenvectors."),
    ("Include y_train in PCA input:", "Target leakage! PCA must be strictly unsupervised (X only).")
], accent=AMBER, bg=AMBER_BG, border=AMBER_BORDER, font_size=11.1)

add_code_box(s12, 6.52, 1.22, 6.26, 2.38, "3. Exact Code — Hloz_M3.ipynb (Cells 17 & 19)", [
    "# Cell 17: Fit strictly on standardized X_train (NO y_train!)",
    "pca_2 = PCA(n_components=2, random_state=42).fit(X_train)",
    "pca_3 = PCA(n_components=3, random_state=42).fit(X_train)",
    "X_test_pca2, X_test_pca3 = pca_2.transform(X_test), pca_3.transform(X_test)",
    "# Cell 19: Rotatable 3D Plotly on the exact same 1,500 test rows",
    "fig_3d = px.scatter_3d(df_pca3_plot, x='PC1', y='PC2', z='PC3',",
    "                       color='Actual Class', opacity=0.65)"
], font_size=9.1)

add_image_fit(s12, os.path.join(M3_FIG_DIR, "fig1_pca_2d_3d.png"), 6.52, 3.72, 6.26, 3.26)

add_notes(s12, """[7:55 - 8:45 | 50 seconds]
Milestone 3 fits two PCA models—2 and 3 components—strictly on X_train with y_train excluded. Because our 11 features are nearly uncorrelated (from Milestone 1), variance is spread evenly (~9% per axis), so 2 components capture only 28.32% and 3 components only 40.15%.
Here is a classic TA what-if: what if we hadn't standardized before PCA? We tested it: PC1 and PC2 jump to 54.1% and 45.9%—100% of variance—purely because raw Balance ($0–$250k) and Salary ($0–$200k) overwhelm Age and NumOfProducts by nine orders of magnitude!""")

# ==============================================================================
# SLIDE 13: M3 REQ 3 — RETRAINED CLASSIFIERS & M2 VS M3 (8:45 - 9:35)
# ==============================================================================
s13 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s13, "12  |  M3 Requirement 3 — M2 vs M3 Comparison", "Retraining GaussianNB & Decision Tree on PCA Features (Cells 20–21)", 13, "8:45 – 9:35")

add_info_box(s13, 0.55, 1.22, 5.75, 1.65, "1. Requirement & Definition", [
    ("M3 Requirement:", "Retrain GaussianNB + Decision Tree on 2-comp & 3-comp PCA; compare against M2 (No PCA) on the exact same test set & metrics."),
    ("Goal of Comparison:", "Measure the trade-off between dimensionality compression and predictive power.")
], accent=ACCENT_BLUE, font_size=11.3)

add_info_box(s13, 0.55, 2.98, 5.75, 1.98, "2. How Results Changed from M2 → M3 (Exact Drop)", [
    ("GaussianNB:", "Macro F1 fell 0.6722 → 0.4434 (2D & 3D); Class 1 F1 collapsed 0.4486 → 0.0000 (predicts 100% Class 0!)."),
    ("Decision Tree (depth=8):", "Macro F1 fell 0.7696 → 0.5252 (2D) & 0.5023 (3D); Class 1 F1 fell 0.6195 → 0.1653 & 0.1203."),
    ("Why Both Dropped:", "60–72% variance lost + overlapping blobs let the 80% prior crush GNB + rotated axes smear DT's sharp feature thresholds.")
], accent=TEAL, font_size=11.1)

add_info_box(s13, 0.55, 5.08, 5.75, 1.90, "4. What If We Increase n_components? (Empirical!)", [
    ("k = 6 (74.6% var):", "GNB F1 = 0.4532 | DT F1 = 0.5500 (still weak — key churn axes still missing)."),
    ("k = 8 (93.3% var):", "GNB F1 jumps to 0.6273 | DT F1 recovers to 0.7030."),
    ("k = 10 (98.7% var):", "GNB F1 = 0.6310 | DT F1 = 0.7320 — STILL below unrotated M2 DT (0.7696) because PCA rotates away from crisp axis-aligned cuts!")
], accent=AMBER, bg=AMBER_BG, border=AMBER_BORDER, font_size=11.1)

add_code_box(s13, 6.52, 1.22, 6.26, 2.15, "3. Exact Code — Hloz_M3.ipynb (Cell 20)", [
    "gnb_pca2 = GaussianNB().fit(X_train_pca2, y_train)",
    "dt_pca2  = DecisionTreeClassifier(max_depth=8, min_samples_split=20,",
    "               min_samples_leaf=10, random_state=42).fit(X_train_pca2, y_train)",
    "gnb_pca3 = GaussianNB().fit(X_train_pca3, y_train)",
    "dt_pca3  = DecisionTreeClassifier(max_depth=8, min_samples_split=20,",
    "               min_samples_leaf=10, random_state=42).fit(X_train_pca3, y_train)"
], font_size=9.1)

add_image_fit(s13, os.path.join(M3_FIG_DIR, "fig2_pca_comparison.png"), 6.52, 3.50, 6.26, 3.48)

add_notes(s13, """[8:45 - 9:35 | 50 seconds]
Cell 20 retrains GaussianNB and Decision Tree on 2D and 3D PCA and compares them to Milestone 2. GaussianNB collapses to 0.0000 Class 1 F1 because the overlapping 2D/3D likelihoods cannot overcome the 80% staying prior. Decision Tree drops from 0.7696 to 0.5252 and 0.5023 because PCA rotates the coordinate system into dense combinations of all 11 features.
What if we increased n_components? We tested k=6, 8, and 10: even at k=10 (98.7% variance), Decision Tree reaches 0.7320—still below Milestone 2's 0.7696 on original unrotated features!""")

# ==============================================================================
# SLIDE 14: DEFENSE SUMMARY & QUICK-REFERENCE CHEAT SHEET (9:35 - 10:00)
# ==============================================================================
s14 = prs.slides.add_slide(BLANK_LAYOUT)
set_bg(s14, NAVY)

bar14 = s14.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.75), Inches(0.9), Inches(0.12), Inches(5.7))
bar14.fill.solid()
bar14.fill.fore_color.rgb = AMBER
bar14.line.fill.background()

tb14_t = s14.shapes.add_textbox(Inches(1.15), Inches(0.85), Inches(11.5), Inches(0.65))
p14 = tb14_t.text_frame.paragraphs[0]
p14.text = "Key Takeaways & Rapid Defense Reference"
p14.font.name = FONT_HEAD
p14.font.size = Pt(34)
p14.font.bold = True
p14.font.color.rgb = WHITE

# Summary table on dark slide
sum_rows = [
    ["Parameter / Concept", "Our Value / Result", "Cell #", "If You Change It → What Happens?"],
    ["Train/Val/Test Split", "7,000 / 1,500 / 1,500 (stratified)", "Cell 2", "Drop stratify → minority ratio drifts; fit before split → leakage"],
    ["Scratch Bayes vs GNB", "Max diff = 2.00 × 10⁻¹⁵ (exact)", "Cells 6,10", "No log-sum-exp → underflow NaN; SMOTE 50/50 → Rec 68%, Prec 39%"],
    ["Decision Threshold", "0.50 (MAP default)", "Cell 6", "0.5 → 0.3: GNB Rec 35% → 54%, F1 0.683; 0.7: Prec 85%, Rec 18%"],
    ["Decision Tree Depth", "max_depth = 8 (Test F1 = 0.7696)", "Cell 12", "depth=3 → underfit (0.657); depth=15 → overfit (Train 0.815, Val 0.723)"],
    ["Logistic Reg C", "C = 1.0 (Test F1 = 0.6013)", "Cell 13", "C=0.001 → Recall crashes to 0.98% (F1 0.454); C=100 → plateaus"],
    ["PCA (2D / 3D)", "28.32% / 40.15% var retained", "Cells 17–20", "Unscaled → Balance/Salary 100%; k=10 (98.7%) → DT 0.732 < M2 0.770"]
]

tbl_s = s14.shapes.add_table(len(sum_rows), 4, Inches(1.15), Inches(1.72), Inches(11.6), Inches(4.05))
tbl = tbl_s.table
for ci, cw in enumerate([2.35, 3.05, 1.15, 5.05]):
    tbl.columns[ci].width = Inches(cw)

for ri, row in enumerate(sum_rows):
    for ci, val in enumerate(row):
        cell = tbl.cell(ri, ci)
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = cell.text_frame.paragraphs[0]
        p.text = val
        p.alignment = PP_ALIGN.CENTER if ci == 2 else PP_ALIGN.LEFT
        p.font.name = FONT_BODY
        p.font.size = Pt(11.5)
        if ri == 0:
            cell.fill.solid()
            cell.fill.fore_color.rgb = AMBER
            p.font.bold = True
            p.font.color.rgb = WHITE
        else:
            cell.fill.solid()
            cell.fill.fore_color.rgb = DEEP_BLUE if ri % 2 == 1 else RGBColor(0x16, 0x32, 0x52)
            p.font.bold = (ci == 0)
            p.font.color.rgb = WHITE if ci in (0, 2) else ICE_BLUE

tb14_q = s14.shapes.add_textbox(Inches(1.15), Inches(6.05), Inches(11.5), Inches(0.6))
pq = tb14_q.text_frame.paragraphs[0]
pq.text = "Thank You!   Team Hloz — Ready for Your Questions."
pq.font.name = FONT_HEAD
pq.font.size = Pt(21)
pq.font.bold = True
pq.font.color.rgb = WHITE

add_notes(s14, """[9:35 - 10:00 | 25 seconds]
This final table summarizes our entire project—every requirement, exact cell number, verified number, and empirical sensitivity test. Our strongest model is Decision Tree (depth 8) on the original 11 features (Macro F1 = 0.7696), our manual Bayes matches GaussianNB to 2e-15, and 2D/3D PCA is best reserved for visualization on uncorrelated tabular data. Thank you—we are ready for your questions!""")

os.makedirs(BASE_DIR, exist_ok=True)
prs.save(OUT_PPTX)
print(f"Updated presentation saved to: {OUT_PPTX}")

for target_dir in [M3_SUBMIT_DIR, FINAL_SUB_DIR]:
    os.makedirs(target_dir, exist_ok=True)
    dst_file = os.path.join(target_dir, "Hloz_M2_M3_Presentation.pptx")
    shutil.copy(OUT_PPTX, dst_file)
    print(f"Copied presentation to: {dst_file}")
