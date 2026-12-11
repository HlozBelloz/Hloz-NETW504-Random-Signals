"""
create_ta_oral_exam_pdf.py
==========================
NETW504 Random Signals and Noise - 10-Minute TA Oral Exam Q&A Pack
Team Name: Hloz

Generates a realistic, timed 10-minute TA Oral Examination PDF:
  presentation/Hloz_M2_M3_TA_Oral_Exam_10Min.pdf
Contains 16 targeted TA questions across 5 timed rounds (total ~10 minutes)
covering Milestones 2 & 3 (evaluated together in one session), with:
- Time budget per question
- What the TA is testing
- Crisp spoken model answer (with exact project numbers)
- Follow-up trap / pushback tip
"""

import os
import shutil
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, KeepTogether
)
from reportlab.pdfgen import canvas

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(BASE_DIR)
M3_SUBMIT_DIR = os.path.join(ROOT_DIR, "m3 submit")
OUT_PDF = os.path.join(BASE_DIR, "Hloz_M2_M3_TA_Oral_Exam_10Min.pdf")


class NumberedCanvas(canvas.Canvas):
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
            self.drawString(50, letter[1] - 34, "NETW504 Random Signals & Noise — 10-Minute TA Oral Exam Prep | Team Hloz")
            self.setStrokeColor(colors.HexColor("#dddddd"))
            self.setLineWidth(0.5)
            self.line(50, letter[1] - 40, letter[0] - 50, letter[1] - 40)
        self.drawRightString(letter[0] - 50, 28, f"Page {self._pageNumber} of {page_count}")
        self.drawString(50, 28, "Team Hloz — Milestones 2 & 3 Combined Oral Evaluation Guide")
        self.setStrokeColor(colors.HexColor("#dddddd"))
        self.setLineWidth(0.5)
        self.line(50, 40, letter[0] - 50, 40)
        self.restoreState()


def build_pdf():
    doc = SimpleDocTemplate(
        OUT_PDF,
        pagesize=letter,
        leftMargin=50,
        rightMargin=50,
        topMargin=50,
        bottomMargin=48
    )
    styles = getSampleStyleSheet()

    title_s = ParagraphStyle('T', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=17, leading=21, textColor=colors.HexColor("#102A43"), spaceAfter=3)
    sub_s = ParagraphStyle('S', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=10, leading=13, textColor=colors.HexColor("#DD6B20"), spaceAfter=4)
    meta_s = ParagraphStyle('M', parent=styles['Normal'], fontName='Helvetica', fontSize=8.3, leading=11.5, textColor=colors.HexColor("#334155"), spaceAfter=6)
    round_s = ParagraphStyle('R', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=11, leading=14, textColor=colors.white, backColor=colors.HexColor("#1A365D"), borderPadding=5, spaceBefore=8, spaceAfter=5, keepWithNext=True)
    q_s = ParagraphStyle('Q', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=9.2, leading=12, textColor=colors.HexColor("#102A43"), spaceBefore=5, spaceAfter=2, keepWithNext=True)
    intent_s = ParagraphStyle('I', parent=styles['Normal'], fontName='Helvetica-Oblique', fontSize=7.8, leading=10, textColor=colors.HexColor("#2B6CB0"), spaceAfter=2)
    ans_s = ParagraphStyle('A', parent=styles['Normal'], fontName='Helvetica', fontSize=8.3, leading=11.4, textColor=colors.HexColor("#1E293B"), spaceAfter=6)
    trap_s = ParagraphStyle('TR', parent=styles['Normal'], fontName='Helvetica', fontSize=7.8, leading=10.5, textColor=colors.HexColor("#9C4221"), backColor=colors.HexColor("#FFFBEB"), borderColor=colors.HexColor("#F6AD55"), borderWidth=0.5, borderPadding=4, spaceBefore=2, spaceAfter=8)
    th_s = ParagraphStyle('TH', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=7.6, leading=9.5, textColor=colors.white, alignment=1)
    tc_s = ParagraphStyle('TC', parent=styles['Normal'], fontName='Helvetica', fontSize=7.6, leading=9.5, textColor=colors.HexColor("#1E293B"))

    story = []
    story.append(Paragraph("NETW504: RANDOM SIGNALS AND NOISE — ORAL DEFENSE PACK", sub_s))
    story.append(Paragraph("10-Minute TA Oral Exam: Questions, Spoken Answers &amp; Traps", title_s))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor("#102A43"), spaceBefore=2, spaceAfter=5))
    story.append(Paragraph(
        "<b>Team:</b> Hloz (Mazen Altelbany 64-12371, Malak Mohamed 64-10784, Suhad Rasheed 64-31506, Sama Ahel 64-19880)<br/>"
        "<b>Scope:</b> Combined Milestones 2 &amp; 3 Evaluation Session  |  <b>Format:</b> 16 Realistic TA Questions (~10 Minutes Total)",
        meta_s
    ))

    # 10-minute pacing summary table
    pace_rows = [
        [Paragraph("Round", th_s), Paragraph("Focus Area", th_s), Paragraph("Questions", th_s), Paragraph("Time Budget", th_s)],
        [Paragraph("Round 1", tc_s), Paragraph("Dataset Prep, Stratification &amp; Data Leakage", tc_s), Paragraph("Q1 – Q3 (3 Qs)", tc_s), Paragraph("1 min 45 sec", tc_s)],
        [Paragraph("Round 2", tc_s), Paragraph("Direct Bayes from Scratch, Priors &amp; Worked Example", tc_s), Paragraph("Q4 – Q7 (4 Qs)", tc_s), Paragraph("2 min 30 sec", tc_s)],
        [Paragraph("Round 3", tc_s), Paragraph("GaussianNB, Decision Tree, Logistic Reg &amp; Imbalance", tc_s), Paragraph("Q8 – Q10 (3 Qs)", tc_s), Paragraph("2 min 00 sec", tc_s)],
        [Paragraph("Round 4", tc_s), Paragraph("Milestone 3 PCA, 2D/3D Visuals &amp; M2 → M3 Drop", tc_s), Paragraph("Q11 – Q14 (4 Qs)", tc_s), Paragraph("2 min 30 sec", tc_s)],
        [Paragraph("Round 5", tc_s), Paragraph("Rapid-Fire Code &amp; Trap Questions", tc_s), Paragraph("Q15 – Q16 (2 Qs)", tc_s), Paragraph("1 min 15 sec", tc_s)],
    ]
    t_pace = Table(pace_rows, colWidths=[1.0*inch, 3.6*inch, 1.3*inch, 1.2*inch])
    t_pace.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#102A43")),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#F8FAFC")]),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
    ]))
    story.append(t_pace)
    story.append(Spacer(1, 4))

    rounds = [
        ("ROUND 1 (0:00 – 1:45)  |  Data Preparation, Stratification &amp; Leakage", [
            ("Q1 [35s]: Why did you fit StandardScaler and OneHotEncoder on X_train only instead of the whole CSV?",
             "Tests whether you truly understand data leakage vs. textbook buzzwords.",
             "StandardScaler computes the feature mean and standard deviation. If we fit it on all 10,000 rows before splitting, the test set's distribution parameters leak into the training features and bias our evaluation. By fitting our ColumnTransformer strictly on the 7,000 training rows and calling transform() on validation and test, those 1,500 test samples stay genuinely unseen.",
             "If TA asks: 'Does median imputation also leak?' → Yes! Computing the median across all 10,000 rows leaks test values into training."),
            ("Q2 [35s]: Why did you split in two steps (70/30 then 50/50) with stratify=y?",
             "Tests practical sklearn knowledge and why stratification matters for imbalanced targets.",
             "scikit-learn's train_test_split only splits into two sets at once, so we split 70% train vs 30% temp, then split temp 50/50 into 15% validation and 15% test. Because our target is imbalanced (79.6% stayed vs 20.4% churned), stratify=y guarantees all three splits have the exact same 20.37% churn rate.",
             "If TA asks: 'What is the validation set used for?' → Strictly for selecting hyperparameters (Decision Tree depth=8 and Logistic Regression C=1.0) so we never tune on the test set."),
            ("Q3 [35s]: Why did you drop RowNumber, CustomerId, Surname, and use drop='first' in OneHotEncoder?",
             "Tests feature engineering intuition and multicollinearity.",
             "RowNumber, CustomerId, and Surname are arbitrary database identifiers with no physical link to churn—keeping them causes overfitting. Using drop='first' avoids the dummy variable trap (perfect multicollinearity): Geography becomes Germany and Spain (France is baseline), and Gender becomes Male (Female is baseline).",
             "If TA asks: 'How many features did you end up with?' → 8 numerical + 3 binary dummy columns = 11 features.")
        ]),
        ("ROUND 2 (1:45 – 4:15)  |  Direct Bayes from Scratch &amp; Worked Example", [
            ("Q4 [40s]: Walk me through how you computed P(Y=k | X) from scratch without using GaussianNB.",
             "Tests core Milestone 2 requirement—proving you didn't just call sklearn.",
             "We counted the training classes to get empirical priors: P(Y=0) = 5574/7000 = 0.7963 and P(Y=1) = 1426/7000 = 0.2037. For each class and each of the 11 features, we computed the training mean and variance (plus 1e-9 * max_var smoothing). Assuming conditional independence, we summed log-Gaussian densities plus log-prior, then normalized with stable softmax so every row sums to 1.0.",
             "If TA asks: 'Why log-space?' → Multiplying 11 small densities causes floating-point underflow to 0.0; log-sum-exp keeps it numerically exact."),
            ("Q5 [35s]: How do you know your scratch Bayes code has no math bugs?",
             "Tests verification discipline.",
             "We compared our scratch posterior probabilities against scikit-learn's GaussianNB.predict_proba() on all 1,500 test samples. The maximum absolute difference was 2.00 × 10^-15—pure IEEE 754 floating-point roundoff—proving mathematical identity.",
             "If TA asks: 'What if you hadn't added var_smoothing?' → Results would still match to ~1e-9, but zero-variance features could trigger division by zero."),
            ("Q6 [40s]: Explain your worked example (Customer 5750). How did the features update the prior?",
             "Tests whether you understand Bayesian updating vs. just printing numbers.",
             "Customer 5750 actually churned. They started with a 4-to-1 prior favoring staying (79.63% vs 20.37%). However, three strong churn signals overpowered that prior: NumOfProducts = 3 (likelihood ratio 6.50), Geography = Germany (LR 2.56), and IsActiveMember = 0 (LR 1.43). Combining all 11 log-likelihoods shifted log-score_1 above log-score_0 by +1.63, flipping the posterior churn probability from 20.37% up to 83.61%.",
             "If TA asks: 'What does LR > 1 mean?' → That feature value is more probable under Churned (Y=1) than Stayed (Y=0), so it multiplies the churn odds upward."),
            ("Q7 [35s]: What happens to the class priors if you balance the training set with SMOTE?",
             "Directly tests the prompt question on rebalancing.",
             "SMOTE forces the empirical training priors to 50/50 instead of 80/20. That removes the prior penalty against churn and boosts recall, but in production the real churn rate is still ~20%. Without recalibrating outputs by the true prior odds ratio P_true(Y=k)/P_train(Y=k), the model will flood the bank with False Positives.",
             "If TA asks: 'Did you rebalance?' → No, we kept original priors so our probabilities remain calibrated to the true population.")
        ]),
        ("ROUND 3 (4:15 – 6:15)  |  Models, Conditional Independence &amp; Imbalance", [
            ("Q8 [40s]: Where is the conditional independence assumption violated in your dataset, and what does it do?",
             "Directly tests Dr. Elshabrawy's hidden note from the Milestone 2 prompt!",
             "Conditional independence assumes p(x_1, x_2 | Y) = p(x_1 | Y)p(x_2 | Y). In Milestone 1, we found Balance and NumOfProducts correlate at -0.304, and German customers hold higher balances. Naive Bayes double-counts correlated evidence, pushing posteriors toward overconfident 0s and 1s. However, the MAP decision only needs the argmax rank to be right, so accuracy stays solid at 82.47%.",
             "If TA asks: 'Which Naive Bayes variant did you choose and why?' → GaussianNB, because our standardized numerical features are continuous; BernoulliNB would binarize and discard magnitude."),
            ("Q9 [40s]: Why is Accuracy misleading here, and which model performed best in Milestone 2?",
             "Tests metric selection under 80/20 class imbalance.",
             "A trivial classifier predicting 0 for everyone gets 79.67% accuracy with 0% churn recall. Logistic Regression got 81.53% accuracy but missed 243 of 305 churners (Class 1 F1 = 0.3092). Using Macro F1, Decision Tree (depth=8) won clearly: 86.73% accuracy, 0.7696 Macro F1, and 0.6195 Class 1 F1, catching 53.1% of churners.",
             "If TA asks: 'Why did Decision Tree beat Logistic Regression?' → Churn is driven by non-linear interactions (e.g., Age + NumOfProducts + Germany). Trees partition non-linear regions; Logistic Regression fits one linear hyperplane."),
            ("Q10 [40s]: How does a Decision Tree decide where to split, and why did you cap max_depth at 8?",
             "Tests algorithmic understanding of conventional ML.",
             "At each node, CART tests feature thresholds and picks the split that maximizes reduction in Gini Impurity (1 - Σ p_k^2). Unconstrained trees memorize training noise—on our tuning curve, depth > 10 overfit while validation Macro F1 peaked at depth 8 (0.7417).",
             "If TA asks: 'What about Logistic Regression's C parameter?' → C = 1/λ is inverse L2 regularization. Very small C (<0.01) shrinks weights to zero and collapses recall; C=1.0 stabilized validation Macro F1.")
        ]),
        ("ROUND 4 (6:15 – 8:45)  |  Milestone 3 PCA &amp; M2 → M3 Drop", [
            ("Q11 [35s]: How did you apply PCA without causing data leakage?",
             "Tests Milestone 3 Section 1 requirement.",
             "We fitted both PCA(n_components=2) and PCA(n_components=3) strictly on the standardized training features X_train, keeping y_train completely outside PCA. Then we applied .transform() to X_val and X_test using the training-fitted eigenvectors.",
             "If TA asks: 'Why must features be standardized before PCA?' → PCA maximizes variance; unscaled Balance ($0–$250k) would completely dominate PC1 over Age (18–92) or NumOfProducts (1–4)."),
            ("Q12 [40s]: Why did 2-component and 3-component PCA only retain 28.32% and 40.15% of variance?",
             "Tests whether you connected Milestone 1 to Milestone 3!",
             "Because our 11 features have very low linear correlation (proved in M1's correlation heatmap). When variables are nearly independent, variance is spread evenly across all 11 dimensions (~9% each), so 2 or 3 orthogonal axes cannot capture most of the energy.",
             "If TA asks: 'When DOES PCA retain 90%+ in 2–3 components?' → When features are heavily correlated/redundant, like pixel intensities or multi-sensor readings."),
            ("Q13 [40s]: Why did GaussianNB's Class 1 F1 drop to 0.0000 after PCA?",
             "Tests deep diagnosis of the M3 result table.",
             "Compressing 11 uncorrelated features into 2D or 3D mixes churners and loyal customers into heavily overlapping Gaussian clouds, as seen in our 2D/3D Plotly scatter plots. Because the likelihoods overlap, they can no longer overcome the 4:1 Stay prior (79.6%), so GaussianNB predicts Class 0 for all 1,500 test samples (79.67% accuracy, 0.0000 Class 1 F1).",
             "If TA asks: 'Wait—doesn't PCA make features uncorrelated, which should HELP Naive Bayes?' → Great point! In theory yes, decorrelation helps NB's independence assumption, but here losing 60–72% of variance far outweighed the benefit of decorrelation."),
            ("Q14 [35s]: Why did Decision Tree also drop from 0.7696 Macro F1 (M2) to 0.5252 / 0.5023 (M3)?",
             "Tests geometric intuition of trees vs. PCA.",
             "Decision Trees make axis-aligned cuts on sharp original features like Age > 42 or NumOfProducts >= 3. PCA rotates the axes into dense linear combinations of all 11 features and discards 60–72% of variance, smearing out those clean decision boundaries.",
             "If TA asks: 'Why was 3-comp slightly lower than 2-comp for Decision Tree (0.5023 vs 0.5252)?' → PC3 added 11.8% noisy variance that did not align with class separation, slightly increasing tree variance on the fixed depth=8.")
        ]),
        ("ROUND 5 (8:45 – 10:00)  |  Rapid-Fire Code &amp; Trap Questions", [
            ("Q15 [35s]: Trap! If you lowered the classification threshold from 0.50 to 0.30, what would happen to Precision, Recall, and Accuracy?",
             "Classic TA threshold-tradeoff trap.",
             "Lowering the threshold classifies more customers as Churned (1). That increases Churn Recall (fewer False Negatives), decreases Churn Precision (more False Positives), and usually slightly lowers overall Accuracy—which can actually be desirable for a bank if losing a customer costs much more than sending a retention offer.",
             "Bonus line: 'In Bayesian Decision Theory, changing the threshold corresponds directly to assigning asymmetric misclassification costs (Bayes Risk).'"),
            ("Q16 [40s]: Show me in Hloz_M3.ipynb where the 2D and 3D plots use the exact same records.",
             "Live notebook check—the TA will ask you to scroll to Cells 18 &amp; 19.",
             "In Cell 18 (2D Matplotlib) and Cell 19 (3D Plotly), both plots index X_test_pca2 and X_test_pca3—the exact same 1,500 untouched test samples—colored by y_test (Stayed=0 in blue, Churned=1 in orange). And Cell 19 uses plotly.express.scatter_3d so you can rotate and zoom live in the notebook.",
             "Keep Hloz_M3.ipynb open at Cells 6, 9, 14, 17, 19, and 20 before your session starts so you can jump straight to them!")
        ])
    ]

    for round_title, q_list in rounds:
        story.append(Paragraph(round_title, round_s))
        for q_text, intent_text, ans_text, trap_text in q_list:
            block = [
                Paragraph(q_text, q_s),
                Paragraph(f"TA Intent: {intent_text}", intent_s),
                Paragraph(f"<b>Spoken Answer:</b> {ans_text}", ans_s),
                Paragraph(f"<b>Pushback / Trap Tip:</b> {trap_text}", trap_s),
            ]
            story.append(KeepTogether(block))

    os.makedirs(BASE_DIR, exist_ok=True)
    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"TA Oral Exam PDF saved to: {OUT_PDF}")

    os.makedirs(M3_SUBMIT_DIR, exist_ok=True)
    shutil.copy(OUT_PDF, os.path.join(M3_SUBMIT_DIR, "Hloz_M2_M3_TA_Oral_Exam_10Min.pdf"))
    print(f"Copied TA Oral Exam PDF to: {os.path.join(M3_SUBMIT_DIR, 'Hloz_M2_M3_TA_Oral_Exam_10Min.pdf')}")


if __name__ == "__main__":
    build_pdf()
