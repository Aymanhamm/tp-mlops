# TP 8, partie 2 : expliquer UNE decision, le dossier de Mme Benali
import json, joblib, numpy as np, pandas as pd, shap
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from lime.lime_tabular import LimeTabularExplainer

m = joblib.load('models/model.pkl')
tr = pd.read_csv('data/prepare/train.csv').drop(columns='fraude')
benali = pd.DataFrame([{'montant': 1800.0, 'anciennete': 30, 'freq_24h': 4, 'nuit': 1}])


def proba(X):
    return m.predict_proba(pd.DataFrame(X, columns=tr.columns))


p = proba(benali)[0, 1]
print('probabilite de fraude :', round(p, 4))

# --- SHAP : valeur de base + contributions = probabilite
sv = shap.TreeExplainer(m)(benali)[0, :, 1]
print('\nSHAP, valeur de base :', round(float(sv.base_values), 4))
for c, v in sorted(zip(tr.columns, sv.values), key=lambda t: -abs(t[1])):
    print(f'  {c:11} {v:+.4f}')
print('  somme       ', round(float(sv.base_values + sv.values.sum()), 4))
shap.plots.waterfall(sv, show=False)
plt.savefig('reports/xai/shap_benali.png', dpi=110, bbox_inches='tight'); plt.close()

# --- LIME : modele lineaire ajuste autour du dossier, avec deux graines
for graine in (42, 7):
    ex = LimeTabularExplainer(tr.values, feature_names=list(tr.columns),
                              class_names=['normale', 'fraude'],
                              categorical_features=[3], random_state=graine)
    e = ex.explain_instance(benali.values[0], proba, num_features=4)
    print(f'\nLIME, graine {graine} (R2 local {e.score:.2f})')
    for regle, poids in e.as_list():
        print(f'  {regle:28} {poids:+.4f}')
    if graine == 42:
        e.as_pyplot_figure()
        plt.savefig('reports/xai/lime_benali.png', dpi=110, bbox_inches='tight'); plt.close()

# --- Contrefactuel : le plus petit changement d'UNE variable qui inverse la decision
print('\nContrefactuels (une seule variable modifiee)')
grilles = {'montant': np.arange(1800, 0, -10.0), 'anciennete': range(30, 121),
           'freq_24h': range(4, -1, -1), 'nuit': [1, 0]}
for champ, valeurs in grilles.items():
    essais = pd.concat([benali.assign(**{champ: v}) for v in valeurs], ignore_index=True)
    ps = proba(essais)[:, 1]
    ok = np.flatnonzero(ps <= 0.5)
    if len(ok):
        i = ok[0]
        print(f'  {champ:11} {benali[champ][0]} -> {essais[champ][i]}  : probabilite {ps[i]:.4f}')
    else:
        print(f'  {champ:11} aucun changement ne suffit (minimum {ps.min():.4f})')
