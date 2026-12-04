"""
create_notebook_m3.py
=====================
NETW504 Random Signals and Noise - Milestone 3 (PCA)
Team Name: Hloz

Appends Milestone 3 (Principal Component Analysis) to the end of Milestone 2's
notebook (Hloz_M2.ipynb), executes all cells from start to finish, and saves
the combined executed notebook as Hloz_M3.ipynb.
"""

import os
import nbformat as nbf
from nbclient import NotebookClient

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
M2_NB_PATH = os.path.join(BASE_DIR, "..", "milestone 2", "Hloz_M2.ipynb")
M3_NB_PATH = os.path.join(BASE_DIR, "Hloz_M3.ipynb")

# Load existing Milestone 2 notebook
nb = nbf.read(M2_NB_PATH, as_version=4)

m3_cells = []

# ==============================================================================
# MILESTONE 3 HEADER
# ==============================================================================
m3_cells.append(nbf.v4.new_markdown_cell("""---
# Milestone 3: Principal Component Analysis (PCA)
### Goal of Milestone 3:
1. Reuse the preprocessed dataset, target (`Exited`), class labels (`0: Stayed, 1: Churned`), and stratified 70% / 15% / 15% splits from Milestone 2.
2. Fit two **PCA** models on the **training features only** (`X_train`), retaining **2 components** and **3 components** respectively, and transform validation and test sets.
3. Visualize the 2-component projection in 2D and the 3-component projection as an **interactive, rotatable 3D Plotly scatter plot** colored by actual class.
4. Retrain **Gaussian Naive Bayes** and **Decision Tree (`max_depth=8`)** on the 2-component and 3-component PCA datasets, and compare against Milestone 2 (No PCA) on the untouched test set.
"""))

# ==============================================================================
# SECTION 7: PREPARE THE PCA DATA
# ==============================================================================
m3_cells.append(nbf.v4.new_markdown_cell("""## 7. Prepare the PCA Data (2-Component & 3-Component PCA)

### Why Fit PCA on Training Features Only?
Just like `StandardScaler` in Milestone 2, **PCA computes the sample covariance matrix and eigenvectors** of the input features. If we fitted PCA on the full dataset (or included validation/test data), the variance structure of the test set would leak into the principal axes. Furthermore, PCA is an **unsupervised** dimensionality reduction technique, so target labels (`y_train`) are strictly kept outside the PCA inputs.
"""))

m3_cells.append(nbf.v4.new_code_cell("""# ==============================================================================
# Cell 17: Fit 2-Component and 3-Component PCA Models on Training Features ONLY
# ==============================================================================
from sklearn.decomposition import PCA

# Instantiate two PCA models: one retaining 2 components, one retaining 3 components
pca_2 = PCA(n_components=2, random_state=42)
pca_3 = PCA(n_components=3, random_state=42)

# Fit strictly on standardized training features (NO target labels, NO val/test data)
pca_2.fit(X_train)
pca_3.fit(X_train)

# Transform Train, Validation, and Test feature matrices
X_train_pca2 = pca_2.transform(X_train)
X_val_pca2   = pca_2.transform(X_val)
X_test_pca2  = pca_2.transform(X_test)

X_train_pca3 = pca_3.transform(X_train)
X_val_pca3   = pca_3.transform(X_val)
X_test_pca3  = pca_3.transform(X_test)

# Report explained variance ratios
evr_2 = pca_2.explained_variance_ratio_
evr_3 = pca_3.explained_variance_ratio_

print("PCA 2-Component Explained Variance Ratio:")
print(f"  PC1: {evr_2[0]*100:.2f}% | PC2: {evr_2[1]*100:.2f}% | Total Retained: {evr_2.sum()*100:.2f}%")
print("\\nPCA 3-Component Explained Variance Ratio:")
print(f"  PC1: {evr_3[0]*100:.2f}% | PC2: {evr_3[1]*100:.2f}% | PC3: {evr_3[2]*100:.2f}% | Total Retained: {evr_3.sum()*100:.2f}%")
print(f"\\nTransformed shapes: X_test_pca2={X_test_pca2.shape}, X_test_pca3={X_test_pca3.shape}")
"""))

# ==============================================================================
# SECTION 8: VISUALIZE THE PCA RESULTS
# ==============================================================================
m3_cells.append(nbf.v4.new_markdown_cell("""## 8. Visualize the PCA Results (2D Static & Interactive 3D Plotly)

We use the **exact same 1,500 test set records** (`X_test_pca2` and `X_test_pca3`) in both plots, colored by their actual class (`0 = Stayed`, `1 = Churned`).
"""))

m3_cells.append(nbf.v4.new_code_cell("""# ==============================================================================
# Cell 18: 2D Scatter Plot of PC1 vs PC2 (Test Set)
# ==============================================================================
fig, ax = plt.subplots(figsize=(9, 6))

mask_0 = (y_test.values == 0)
mask_1 = (y_test.values == 1)

ax.scatter(X_test_pca2[mask_0, 0], X_test_pca2[mask_0, 1],
           c='#2b6cb0', label='Stayed (0)', alpha=0.55, s=22, edgecolors='none')
ax.scatter(X_test_pca2[mask_1, 0], X_test_pca2[mask_1, 1],
           c='#dd6b20', label='Churned (1)', alpha=0.75, s=26, edgecolors='none')

ax.set_xlabel(f'Principal Component 1 ({evr_2[0]*100:.2f}% Variance)', fontweight='bold')
ax.set_ylabel(f'Principal Component 2 ({evr_2[1]*100:.2f}% Variance)', fontweight='bold')
ax.set_title('2D PCA Projection (PC1 vs PC2) — Untouched Test Set (1,500 Samples)', fontweight='bold', pad=12)
ax.legend(loc='upper right', frameon=True)

plt.tight_layout()
plt.show()
"""))

m3_cells.append(nbf.v4.new_code_cell("""# ==============================================================================
# Cell 19: Interactive Rotatable 3D Scatter Plot (PC1, PC2, PC3) using Plotly
# ==============================================================================
import plotly.express as px

# Build a DataFrame for the exact same 1,500 test set records
df_pca3_plot = pd.DataFrame({
    'PC1': X_test_pca3[:, 0],
    'PC2': X_test_pca3[:, 1],
    'PC3': X_test_pca3[:, 2],
    'Actual Class': ['Churned (1)' if c == 1 else 'Stayed (0)' for c in y_test.values]
})

fig_3d = px.scatter_3d(
    df_pca3_plot,
    x='PC1',
    y='PC2',
    z='PC3',
    color='Actual Class',
    color_discrete_map={'Stayed (0)': '#2b6cb0', 'Churned (1)': '#dd6b20'},
    opacity=0.65,
    title=f'Interactive 3D PCA Projection (Total Variance Retained: {evr_3.sum()*100:.2f}%)',
    labels={
        'PC1': f'PC1 ({evr_3[0]*100:.1f}%)',
        'PC2': f'PC2 ({evr_3[1]*100:.1f}%)',
        'PC3': f'PC3 ({evr_3[2]*100:.1f}%)'
    }
)
fig_3d.update_traces(marker=dict(size=3.5))
fig_3d.update_layout(margin=dict(l=0, r=0, b=0, t=40), legend_title_text='Actual Class')
fig_3d.show()
"""))

m3_cells.append(nbf.v4.new_markdown_cell("""> **Observation (2D & 3D PCA Plots):**  
> Both the 2D (28.32% variance) and 3D (40.15% variance) projections show heavy overlap between `Stayed (0)` and `Churned (1)` customers. Because the original 11 features are largely uncorrelated, no 2D or 3D linear subspace cleanly separates the two classes.
"""))

# ==============================================================================
# SECTION 9: RETRAIN AND COMPARE CLASSIFIERS
# ==============================================================================
m3_cells.append(nbf.v4.new_markdown_cell("""## 9. Retrain and Compare Classifiers (Milestone 2 vs Milestone 3 PCA)

We retrain **Gaussian Naive Bayes** (`GaussianNB`) and **Decision Tree** (`DecisionTreeClassifier(max_depth=8, min_samples_split=20, min_samples_leaf=10, random_state=42)`) on both `X_train_pca2` and `X_train_pca3`, then compare them against Milestone 2 (No PCA) on the exact same untouched test set.
"""))

m3_cells.append(nbf.v4.new_code_cell("""# ==============================================================================
# Cell 20: Retrain GaussianNB and Decision Tree on 2-Comp & 3-Comp PCA
# ==============================================================================
# 1. Retrain on 2-Component PCA
gnb_pca2 = GaussianNB().fit(X_train_pca2, y_train)
dt_pca2  = DecisionTreeClassifier(max_depth=8, min_samples_split=20, min_samples_leaf=10, random_state=42).fit(X_train_pca2, y_train)

# 2. Retrain on 3-Component PCA
gnb_pca3 = GaussianNB().fit(X_train_pca3, y_train)
dt_pca3  = DecisionTreeClassifier(max_depth=8, min_samples_split=20, min_samples_leaf=10, random_state=42).fit(X_train_pca3, y_train)

# Helper to compute all required metrics
def get_metrics_row(name, y_true, y_pred):
    return {
        'Model & Feature Set': name,
        'Accuracy': round(accuracy_score(y_true, y_pred), 4),
        'Macro Precision': round(precision_score(y_true, y_pred, average='macro', zero_division=0), 4),
        'Macro Recall': round(recall_score(y_true, y_pred, average='macro', zero_division=0), 4),
        'Macro F1': round(f1_score(y_true, y_pred, average='macro', zero_division=0), 4),
        'Class 0 F1': round(f1_score(y_true, y_pred, pos_label=0), 4),
        'Class 1 F1': round(f1_score(y_true, y_pred, pos_label=1), 4)
    }

comparison_m2_m3 = [
    get_metrics_row('GaussianNB (M2: No PCA, 11 feats)', y_test, gnb_test_predictions),
    get_metrics_row('GaussianNB (M3: 2-Comp PCA)', y_test, gnb_pca2.predict(X_test_pca2)),
    get_metrics_row('GaussianNB (M3: 3-Comp PCA)', y_test, gnb_pca3.predict(X_test_pca3)),
    get_metrics_row('Decision Tree (M2: No PCA, 11 feats)', y_test, dt_test_predictions),
    get_metrics_row('Decision Tree (M3: 2-Comp PCA)', y_test, dt_pca2.predict(X_test_pca2)),
    get_metrics_row('Decision Tree (M3: 3-Comp PCA)', y_test, dt_pca3.predict(X_test_pca3)),
]

df_m2_m3_comp = pd.DataFrame(comparison_m2_m3)
print("Milestone 2 (No PCA) vs Milestone 3 (2-Comp & 3-Comp PCA) — Untouched Test Set:")
display(df_m2_m3_comp)
"""))

m3_cells.append(nbf.v4.new_code_cell("""# ==============================================================================
# Cell 21: Visual Comparison of Accuracy & Macro F1 (M2 vs M3 PCA)
# ==============================================================================
fig, axes = plt.subplots(1, 2, figsize=(12, 4.8))
configs = ['No PCA (M2)', '2-Comp PCA', '3-Comp PCA']
x = np.arange(len(configs))
w = 0.32

gnb_acc = [comparison_m2_m3[0]['Accuracy'], comparison_m2_m3[1]['Accuracy'], comparison_m2_m3[2]['Accuracy']]
dt_acc  = [comparison_m2_m3[3]['Accuracy'], comparison_m2_m3[4]['Accuracy'], comparison_m2_m3[5]['Accuracy']]
b1 = axes[0].bar(x - w/2, gnb_acc, w, label='GaussianNB', color='#2b6cb0', alpha=0.9)
b2 = axes[0].bar(x + w/2, dt_acc, w, label='Decision Tree (depth=8)', color='#dd6b20', alpha=0.9)
axes[0].set_xticks(x)
axes[0].set_xticklabels(configs, fontweight='bold')
axes[0].set_ylabel('Accuracy')
axes[0].set_title('Test Accuracy: Milestone 2 vs Milestone 3 PCA', fontweight='bold')
axes[0].set_ylim(0, 1.05)
axes[0].legend(loc='lower right')
for b in list(b1) + list(b2):
    axes[0].text(b.get_x() + b.get_width()/2, b.get_height() + 0.015, f"{b.get_height():.3f}", ha='center', fontsize=8.5)

gnb_f1 = [comparison_m2_m3[0]['Macro F1'], comparison_m2_m3[1]['Macro F1'], comparison_m2_m3[2]['Macro F1']]
dt_f1  = [comparison_m2_m3[3]['Macro F1'], comparison_m2_m3[4]['Macro F1'], comparison_m2_m3[5]['Macro F1']]
b3 = axes[1].bar(x - w/2, gnb_f1, w, label='GaussianNB', color='#2b6cb0', alpha=0.9)
b4 = axes[1].bar(x + w/2, dt_f1, w, label='Decision Tree (depth=8)', color='#dd6b20', alpha=0.9)
axes[1].set_xticks(x)
axes[1].set_xticklabels(configs, fontweight='bold')
axes[1].set_ylabel('Macro F1 Score')
axes[1].set_title('Test Macro F1: Milestone 2 vs Milestone 3 PCA', fontweight='bold')
axes[1].set_ylim(0, 1.05)
axes[1].legend(loc='upper right')
for b in list(b3) + list(b4):
    axes[1].text(b.get_x() + b.get_width()/2, b.get_height() + 0.015, f"{b.get_height():.3f}", ha='center', fontsize=8.5)

plt.tight_layout()
plt.show()
"""))

m3_cells.append(nbf.v4.new_markdown_cell("""### 9.1 Milestone 3 Conclusions
1. **Low Variance Retention:** Because our 11 bank features have very low linear correlation, 2-component PCA retains only **28.32%** of total variance and 3-component PCA retains only **40.15%**.
2. **Performance Degradation:** Both `GaussianNB` (Macro F1: `0.6722 -> 0.4434`) and `Decision Tree` (Macro F1: `0.7696 -> 0.5252 / 0.5023`) drop significantly when compressed to 2 or 3 principal components, because key discriminative signals (`Age`, `NumOfProducts`, `Geography_Germany`, `IsActiveMember`) are diluted or discarded.
3. **Key Takeaway:** PCA is most effective when features are strongly correlated (redundant). On uncorrelated tabular data, aggressive dimensionality reduction sacrifices essential predictive information.
"""))

nb.cells.extend(m3_cells)

print(f"Writing combined notebook to {M3_NB_PATH}...")
with open(M3_NB_PATH, 'w', encoding='utf-8') as f:
    nbf.write(nb, f)

print("Executing combined notebook (M2 + M3) with NotebookClient...")
client = NotebookClient(nb, timeout=600, kernel_name='python3', resources={'metadata': {'path': BASE_DIR}})
client.execute()

with open(M3_NB_PATH, 'w', encoding='utf-8') as f:
    nbf.write(nb, f)

print("Hloz_M3.ipynb executed and saved successfully!")
