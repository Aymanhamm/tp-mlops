# TP MLOps : détection de fraude

Travaux pratiques du module MLOps. Ayman Hammouch.

Tous les TP suivent le même fil : un modèle qui estime si une transaction bancaire est une fraude, d'abord entraîné et suivi, puis versionné, expliqué, automatisé, déployé, sécurisé et utilisé par des applications.

Le même dossier sert de contrôle du début à la fin : Mme Benali, 1 800 MAD, compte de 30 mois, 4 opérations en 24 h, de nuit. Le modèle doit répondre **0,8899**, partout.

## Sommaire

| TP | Sujet | Compte rendu | Code |
|---|---|---|---|
| 1 | Découverte des outils MLOps | [TP01](comptes-rendus/TP01.md) | `donnees.py`, `src/train.py`, `run_tp1.ps1` |
| 2 | Pipeline simple avec règle de qualité | [TP02](comptes-rendus/TP02.md) | `pipeline.py`, `params.yaml`, `src/preparer.py`, `entrainer.py`, `evaluer.py` |
| 3 | Suivi et registre avec MLflow | [TP03](comptes-rendus/TP03.md) | `src/train_complet.py`, `src/retour_arriere.py` |
| 4 | Versionner les données avec DVC | [TP04](comptes-rendus/TP04.md) | `dvc.yaml`, `dvc.lock` |
| 5 | AutoML et low-code (FLAML, Orange) | [TP05](comptes-rendus/TP05.md) | `src/automl.py`, `workflows/` |
| 6 | Déployer un modèle AutoML (H2O, FLAML) | [TP06](comptes-rendus/TP06.md) | `src/h2o_automl.py`, `src/flaml_automl.py`, `src/client.py` |
| 7 | Automatiser (Prefect, Node-RED) | [TP07](comptes-rendus/TP07.md) | `flow_mlops.py`, `nodered/flows.json` |
| 8 | Expliquer les décisions (SHAP, LIME) | [TP08](comptes-rendus/TP08.md) | `src/xai_global.py`, `src/xai_local.py` |
| 9 | Docker et Kubernetes | [TP09](comptes-rendus/TP09.md) | [`fraude-api/`](fraude-api) |
| 10 | API REST et sécurité | [TP10](comptes-rendus/TP10.md) | [`tp10-api/`](tp10-api) |
| 11 | Applications web et mobile | [TP11](comptes-rendus/TP11.md) | [`tp11-projet/`](tp11-projet) |

Les sorties de commandes et les captures d'écran sont dans [`captures/`](captures), un dossier par TP.

## Lancer le projet

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt

python donnees.py        # recrée data/transactions.csv, toujours identique (graine fixe)
mlflow server --host 127.0.0.1 --port 5000 --backend-store-uri sqlite:///mlflow.db   # autre terminal
python pipeline.py       # prépare, entraîne, évalue, enregistre si F1 >= 0,82
dvc repro                # même pipeline, mais ne relance que ce qui a changé
```

Les données ne sont pas dans Git : elles sont suivies par DVC, et mon stockage DVC est un dossier local. `python donnees.py` suffit pour les retrouver.
Les TP 9 à 11 ont leur propre dossier avec leur `requirements.txt` ou leur `Dockerfile`.

## Ce qui manque

- TP 5 : les trois recherches FLAML (10, 60 et 120 s) n'ont pas de journal ici, et le composant AutoML de KNIME n'a pas été exécuté.
- TP 6 : scripts présents, mais pas les sorties d'exécution. Le tableau utilise les valeurs de l'énoncé.
- TP 11 : application Flutter testée dans le navigateur, pas sur un téléphone.
