# Comparaison (TP 6)

Mesures faites sur mon poste, détail dans [TP06.md](../comptes-rendus/TP06.md).

| Critère | Manuel (TP 3) | H2O AutoML | FLAML |
|---|---|---|---|
| F1 sur le jeu test | 0,8669 | 0,8613 | 0,8359 |
| Modèle retenu | forêt | Stacked Ensemble | LightGBM |
| Latence médiane | non mesurée | 153 à 176 ms | 25 à 28 ms |
| Taille du modèle | 7,8 Mo | 5,4 Mo | 44 Ko |
| Dépendances en production | Python | Python, Java et serveur H2O | Python |
| Explicabilité | importances des variables | faible (ensemble de 10 modèles) | bonne (un modèle) |

H2O n'apporte pas de gain ici : F1 un peu plus bas que la forêt manuelle, latence 6 fois plus élevée que FLAML et un serveur Java de plus à maintenir. FLAML perd 3 centièmes de F1 mais il est petit et rapide. Je garderais la forêt si sa latence convient, sinon FLAML.
