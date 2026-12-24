# TP 8, partie 1 : explications globales de la foret (models/model.pkl)
import os, json, joblib, shap, pandas as pd
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.inspection import permutation_importance, PartialDependenceDisplay

os.makedirs('reports/xai', exist_ok=True)
m = joblib.load('models/model.pkl')
te = pd.read_csv('data/prepare/test.csv')
X, y = te.drop(columns='fraude'), te['fraude']

# 1. importance interne de la foret (baisse d'impurete, calculee sur l'apprentissage)
gini = pd.Series(m.feature_importances_, X.columns)
# 2. importance par permutation : baisse du F1 quand on melange une colonne du test
perm = permutation_importance(m, X, y, scoring='f1', n_repeats=10, random_state=42)
perm = pd.Series(perm.importances_mean, X.columns)
# 3. SHAP : moyenne des contributions absolues a la probabilite de fraude
ech = X.sample(300, random_state=42)               # 300 lignes suffisent et restent rapides
sv = shap.TreeExplainer(m)(ech)[:, :, 1]           # classe 1 = fraude
shap_moy = pd.Series(abs(sv.values).mean(axis=0), X.columns)

tab = pd.DataFrame({'gini': gini, 'permutation': perm, 'shap': shap_moy}).round(4)
tab = tab.sort_values('shap', ascending=False)
print(tab.to_string())
json.dump(tab.to_dict(), open('reports/xai/importances_globales.json', 'w'), indent=2)

shap.plots.beeswarm(sv, show=False)
plt.savefig('reports/xai/shap_global.png', dpi=110, bbox_inches='tight'); plt.close()

fig, ax = plt.subplots(1, 3, figsize=(13, 3.8))
PartialDependenceDisplay.from_estimator(m, X.astype(float), ['montant', 'anciennete', 'freq_24h'], ax=ax)
plt.savefig('reports/xai/dependance_partielle.png', dpi=110, bbox_inches='tight')
