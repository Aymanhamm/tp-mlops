# Comparaison (TP 6)

Colonnes H2O et FLAML : valeurs de référence données dans l'énoncé du TP, pas des mesures de mon poste.

| Critère | Manuel (TP 3) | H2O AutoML | FLAML |
|---|---|---|---|
| F1 sur le jeu test | 0,8669 | 0,8464 | 0,8359 |
| Modèle retenu | forêt | Stacked Ensemble | LightGBM |
| Latence médiane | non mesurée | 260 à 450 ms | 6 à 8 ms |
| Taille du modèle | 7,8 Mo | 4,7 Mo | 44 Ko |
| Dépendances en production | Python | Python, Java et serveur H2O | Python |
| Explicabilité | importances des variables | faible (ensemble de 10 modèles) | bonne (un modèle) |

H2O n'apporte pas de gain ici : F1 plus bas que la forêt manuelle, latence bien plus élevée et un serveur Java de plus à maintenir. FLAML perd 3 centièmes de F1 mais il est petit et rapide. Je garderais la forêt si sa latence convient, sinon FLAML.
