# TP 11 : bilan

Parcours mobile : Flutter. Appareil : navigateur (application web sur le port 8082).

## Contrat (étape 3)

| Champ envoyé | Type | Bornes | Champ renvoyé | Type |
|---|---|---|---|---|
| montant | nombre | > 0, max 1 000 000 | fraude | booléen |
| anciennete | entier | 0 à 600 | probabilite | nombre |
| freq_24h | entier | 0 à 500 | version_modele | texte |
| nuit | entier | 0 ou 1 | id_requete | texte |

Codes : 200 réponse, 401 clé absente ou fausse, 422 données invalides, 429 trop de requêtes, 500 erreur interne.
Adresse de l'API : `http://localhost:8000`, `POST /v1/predict`.

## Flask et Django (étapes 4 à 9)

| Test | Flask v1 | Flask v2 | Django |
|---|---|---|---|
| Mme Benali | fraude, 0.8899 | fraude, 0.8899 | fraude, 0,8899, avec référence |
| montant = -5 | « Transaction normale », 0.0011 | « Valeur hors bornes : montant » | refusé par le formulaire, aucun appel à l'API |
| API arrêtée | sans objet (modèle dans le site) | sans objet | « Service de prediction indisponible, reessayez plus tard. » |

Captures : `captures/tp11/flask_*.png`, `django_*.png`. Dans mes essais Flask tournait sur 5001 / 5002 et Django sur 8085, car 5000 et 8080 étaient pris.

## Plan de tests (étape 17)

| # | Test | Message attendu | Obtenu | Capture |
|---|---|---|---|---|
| 1 | Mme Benali | verdict, 0.8899, version, référence | « Fraude probable : probabilite 0.8899, modele 1.0.0 - ref. 751b1a16 » | [benali.png](../captures/tp11/benali.png) |
| 2 | montant = -5 | Donnees saisies invalides. | conforme | [montant_negatif.png](../captures/tp11/montant_negatif.png) |
| 3 | mauvaise clé | Application non autorisee. | conforme | [mauvaise_cle.png](../captures/tp11/mauvaise_cle.png) |
| 4 | conteneur arrêté | Pas de connexion / Service indisponible | conforme dans l'application et dans Django | [api_arretee.png](../captures/tp11/api_arretee.png), [django_conteneur_arrete.png](../captures/tp11/django_conteneur_arrete.png) |
| 5 | API muette | Le service ne repond pas, reessayez. | conforme après environ 8 s, bouton bloqué pendant l'attente | [chargement.png](../captures/tp11/chargement.png), [api_muette.png](../captures/tp11/api_muette.png) |
| 6 | sans CORS (web) | Pas de connexion au service. | conforme, OPTIONS refusé (400) dans le journal | [sans_cors.png](../captures/tp11/sans_cors.png) |
| 7 | Django, montant -5 | refusé, aucune ligne dans le journal | conforme | [django_montant_negatif.png](../captures/tp11/django_montant_negatif.png) |
| 8 | mode avion (téléphone) | Pas de connexion au service. | non fait, pas de test sur téléphone | |

Sorties complètes : [05_plan_de_tests.txt](../captures/tp11/05_plan_de_tests.txt). Couche service sans écran : [04_couche_service.txt](../captures/tp11/04_couche_service.txt).

## Trace (étape 16)

Référence application : `81b6b051`. Référence Django : `eec81631`. Lignes du journal du conteneur :

```
prediction id=81b6b051 version=1.0.0 proba=0.8899 duree_ms=582.0
prediction id=eec81631 version=1.0.0 proba=0.8899 duree_ms=422.8
```

Une ligne OPTIONS précède l'appel de l'application web (pré-vérification CORS), pas celui de Django.
