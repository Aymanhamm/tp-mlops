# Comparatif des approches (TP 5)

| Approche | F1 classe 1 | Coût | Explicabilité | Export |
|---|---|---|---|---|
| Manuel (TP 3) | 0,8669 | 0 MAD | bonne (importances, SHAP) | MLflow |
| FLAML 60 s | 0,8636 (valeur de l'énoncé) | 0 MAD | bonne, un seul modèle | MLflow |
| Orange, Gradient Boosting | 0,837 | 0 MAD | moyenne | `.pkcls` |
| KNIME, meilleur modèle (Gradient Boosted Trees) | 0,521 | 0 MAD | moyenne | `.knwf` |
| KNIME, composant AutoML | non exécuté | 0 MAD | | workflow de déploiement |

- Manuel : pour un modèle important, suivi dans la durée, avec quelqu'un qui code.
- FLAML : pour avoir vite une bonne base de comparaison en Python.
- Orange : pour explorer un jeu de données ou expliquer une démarche à des non-développeurs.
- KNIME : pour une équipe métier avec des traitements visuels répétés, à condition de vérifier les réglages par défaut.
- Un écart de 1 ou 2 centièmes entre deux lignes ne veut rien dire, les partages de données ne sont pas identiques.
