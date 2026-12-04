"""
generate_assets_m3.py
=====================
NETW504 Random Signals and Noise - Milestone 3 (PCA)
Team Name: Hloz
Author: Mazen Mohamed Hamdy Altelbany (ID: 64-12371) & Team Hloz

Reuses the exact Milestone 2 preprocessing pipeline and splits, fits 2-component
and 3-component PCA models on training features only, retrains GaussianNB and
Decision Tree (depth=8), and generates figures + summary_data_m3.json.
"""

import os
import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.decomposition import PCA
from sklearn.naive_bayes import GaussianNB
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
)

sns.set_theme(style="whitegrid", font="sans-serif")
plt.rcParams.update({
    'font.size': 10,
    'axes.labelsize': 11,
    'axes.titlesize': 12,
    'xtick.labelsize': 9,
    'ytick.labelsize': 9,
    'legend.fontsize': 9
})

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FIGURES_DIR = os.path.join(BASE_DIR, "figures")
DATA_PATH = os.path.join(BASE_DIR, "..", "data set", "Churn_Modelling.csv")
os.makedirs(FIGURES_DIR, exist_ok=True)

# 1. Load & Split (Exact Milestone 2 setup)
df_raw = pd.read_csv(DATA_PATH)
df = df_raw.drop(columns=['RowNumber', 'CustomerId', 'Surname'])

target_col = 'Exited'
feature_cols = [c for c in df.columns if c != target_col]
numeric_cols = ['CreditScore', 'Age', 'Tenure', 'Balance', 'NumOfProducts', 'HasCrCard', 'IsActiveMember', 'EstimatedSalary']
categorical_cols = ['Geography', 'Gender']

X = df[feature_cols].copy()
y = df[target_col].copy()

X_train_raw, X_temp_raw, y_train, y_temp = train_test_split(
    X, y, test_size=0.30, random_state=42, stratify=y
)
X_val_raw, X_test_raw, y_val, y_test = train_test_split(
    X_temp_raw, y_temp, test_size=0.50, random_state=42, stratify=y_temp
)

# 2. Preprocessing (Fit on Train ONLY)
num_transformer = Pipeline(steps=[
    ('imputer', SimpleImputer(strategy='median')),
    ('scaler', StandardScaler())
])
cat_transformer = Pipeline(steps=[
    ('imputer', SimpleImputer(strategy='most_frequent')),
    ('ohe', OneHotEncoder(drop='first', sparse_output=False, handle_unknown='ignore'))
])
preprocessor = ColumnTransformer(transformers=[
    ('num', num_transformer, numeric_cols),
    ('cat', cat_transformer, categorical_cols)
])

preprocessor.fit(X_train_raw)
X_train = preprocessor.transform(X_train_raw)
X_val = preprocessor.transform(X_val_raw)
X_test = preprocessor.transform(X_test_raw)

# 3. Fit PCA Models on Training Features ONLY
pca_2 = PCA(n_components=2, random_state=42)
pca_2.fit(X_train)
X_train_pca2 = pca_2.transform(X_train)
X_val_pca2 = pca_2.transform(X_val)
X_test_pca2 = pca_2.transform(X_test)

pca_3 = PCA(n_components=3, random_state=42)
pca_3.fit(X_train)
X_train_pca3 = pca_3.transform(X_train)
X_val_pca3 = pca_3.transform(X_val)
X_test_pca3 = pca_3.transform(X_test)

evr_2 = pca_2.explained_variance_ratio_
evr_3 = pca_3.explained_variance_ratio_
print(f"PCA 2-Component Explained Variance Ratio: {evr_2} (Total: {evr_2.sum()*100:.2f}%)")
print(f"PCA 3-Component Explained Variance Ratio: {evr_3} (Total: {evr_3.sum()*100:.2f}%)")

# 4. Retrain Classifiers (GaussianNB and Decision Tree depth=8)
def evaluate_model(name, y_true, y_pred):
    return {
        'Model': name,
        'Accuracy': round(float(accuracy_score(y_true, y_pred)), 4),
        'Macro Precision': round(float(precision_score(y_true, y_pred, average='macro', zero_division=0)), 4),
        'Macro Recall': round(float(recall_score(y_true, y_pred, average='macro', zero_division=0)), 4),
        'Macro F1': round(float(f1_score(y_true, y_pred, average='macro', zero_division=0)), 4),
        'Class 0 F1': round(float(f1_score(y_true, y_pred, pos_label=0)), 4),
        'Class 1 F1': round(float(f1_score(y_true, y_pred, pos_label=1)), 4)
    }

# Baseline M2 (No PCA, 11 features)
gnb_m2 = GaussianNB().fit(X_train, y_train)
dt_m2 = DecisionTreeClassifier(max_depth=8, min_samples_split=20, min_samples_leaf=10, random_state=42).fit(X_train, y_train)

# M3 (2-Component PCA)
gnb_pca2 = GaussianNB().fit(X_train_pca2, y_train)
dt_pca2 = DecisionTreeClassifier(max_depth=8, min_samples_split=20, min_samples_leaf=10, random_state=42).fit(X_train_pca2, y_train)

# M3 (3-Component PCA)
gnb_pca3 = GaussianNB().fit(X_train_pca3, y_train)
dt_pca3 = DecisionTreeClassifier(max_depth=8, min_samples_split=20, min_samples_leaf=10, random_state=42).fit(X_train_pca3, y_train)

results = [
    evaluate_model("GaussianNB (M2: No PCA)", y_test, gnb_m2.predict(X_test)),
    evaluate_model("GaussianNB (M3: 2-Comp PCA)", y_test, gnb_pca2.predict(X_test_pca2)),
    evaluate_model("GaussianNB (M3: 3-Comp PCA)", y_test, gnb_pca3.predict(X_test_pca3)),
    evaluate_model("Decision Tree (M2: No PCA)", y_test, dt_m2.predict(X_test)),
    evaluate_model("Decision Tree (M3: 2-Comp PCA)", y_test, dt_pca2.predict(X_test_pca2)),
    evaluate_model("Decision Tree (M3: 3-Comp PCA)", y_test, dt_pca3.predict(X_test_pca3)),
]

df_results = pd.DataFrame(results)
print("\nComparison Table (Untouched Test Set):")
print(df_results.to_string(index=False))

# 5. Generate Figure 1: 2D and 3D PCA Scatter Plots (Test Set, 1,500 samples)
fig = plt.figure(figsize=(13, 5.2))

# 2D Scatter
ax1 = fig.add_subplot(1, 2, 1)
mask_0 = (y_test.values == 0)
mask_1 = (y_test.values == 1)
ax1.scatter(X_test_pca2[mask_0, 0], X_test_pca2[mask_0, 1], c='#2b6cb0', label='Stayed (0)', alpha=0.5, s=18, edgecolors='none')
ax1.scatter(X_test_pca2[mask_1, 0], X_test_pca2[mask_1, 1], c='#dd6b20', label='Churned (1)', alpha=0.7, s=22, edgecolors='none')
ax1.set_xlabel(f'PC1 ({evr_2[0]*100:.1f}% var)')
ax1.set_ylabel(f'PC2 ({evr_2[1]*100:.1f}% var)')
ax1.set_title('A. 2-Component PCA Projection (Test Set)', fontweight='bold')
ax1.legend(loc='upper right', frameon=True)

# 3D Scatter
ax2 = fig.add_subplot(1, 2, 2, projection='3d')
ax2.scatter(X_test_pca3[mask_0, 0], X_test_pca3[mask_0, 1], X_test_pca3[mask_0, 2], c='#2b6cb0', label='Stayed (0)', alpha=0.45, s=15)
ax2.scatter(X_test_pca3[mask_1, 0], X_test_pca3[mask_1, 1], X_test_pca3[mask_1, 2], c='#dd6b20', label='Churned (1)', alpha=0.65, s=18)
ax2.set_xlabel(f'PC1 ({evr_3[0]*100:.1f}%)', labelpad=6)
ax2.set_ylabel(f'PC2 ({evr_3[1]*100:.1f}%)', labelpad=6)
ax2.set_zlabel(f'PC3 ({evr_3[2]*100:.1f}%)', labelpad=6)
ax2.set_title('B. 3-Component PCA Projection (Test Set)', fontweight='bold')
ax2.legend(loc='upper right', frameon=True)

plt.tight_layout()
fig1_path = os.path.join(FIGURES_DIR, "fig1_pca_2d_3d.png")
plt.savefig(fig1_path, dpi=300)
plt.close()
print(f"Saved {fig1_path}")

# 6. Generate Figure 2: M2 vs M3 (2-Comp PCA & 3-Comp PCA) Performance Comparison
fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))

configs = ['No PCA (M2)', '2-Comp PCA', '3-Comp PCA']
x = np.arange(len(configs))
w = 0.32

# Subplot A: Accuracy
gnb_acc = [results[0]['Accuracy'], results[1]['Accuracy'], results[2]['Accuracy']]
dt_acc = [results[3]['Accuracy'], results[4]['Accuracy'], results[5]['Accuracy']]
b1 = axes[0].bar(x - w/2, gnb_acc, w, label='GaussianNB', color='#2b6cb0', alpha=0.9)
b2 = axes[0].bar(x + w/2, dt_acc, w, label='Decision Tree (depth=8)', color='#dd6b20', alpha=0.9)
axes[0].set_xticks(x)
axes[0].set_xticklabels(configs, fontweight='bold')
axes[0].set_ylabel('Accuracy')
axes[0].set_title('A. Test Accuracy: M2 vs M3 PCA', fontweight='bold')
axes[0].set_ylim(0, 1.05)
axes[0].legend(loc='lower right')
for b in list(b1) + list(b2):
    axes[0].text(b.get_x() + b.get_width()/2, b.get_height() + 0.015, f"{b.get_height():.3f}", ha='center', fontsize=8)

# Subplot B: Macro F1
gnb_f1 = [results[0]['Macro F1'], results[1]['Macro F1'], results[2]['Macro F1']]
dt_f1 = [results[3]['Macro F1'], results[4]['Macro F1'], results[5]['Macro F1']]
b3 = axes[1].bar(x - w/2, gnb_f1, w, label='GaussianNB', color='#2b6cb0', alpha=0.9)
b4 = axes[1].bar(x + w/2, dt_f1, w, label='Decision Tree (depth=8)', color='#dd6b20', alpha=0.9)
axes[1].set_xticks(x)
axes[1].set_xticklabels(configs, fontweight='bold')
axes[1].set_ylabel('Macro F1 Score')
axes[1].set_title('B. Test Macro F1: M2 vs M3 PCA', fontweight='bold')
axes[1].set_ylim(0, 1.05)
axes[1].legend(loc='upper right')
for b in list(b3) + list(b4):
    axes[1].text(b.get_x() + b.get_width()/2, b.get_height() + 0.015, f"{b.get_height():.3f}", ha='center', fontsize=8)

plt.tight_layout()
fig2_path = os.path.join(FIGURES_DIR, "fig2_pca_comparison.png")
plt.savefig(fig2_path, dpi=300)
plt.close()
print(f"Saved {fig2_path}")

# Save summary JSON
summary_m3 = {
    'evr_2': [float(v) for v in evr_2],
    'evr_2_total': float(evr_2.sum()),
    'evr_3': [float(v) for v in evr_3],
    'evr_3_total': float(evr_3.sum()),
    'results': results
}
with open(os.path.join(BASE_DIR, "summary_data_m3.json"), "w") as f:
    json.dump(summary_m3, f, indent=2)

print("Milestone 3 asset generation complete!")
