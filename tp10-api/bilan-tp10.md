# TP 10 : bilan

## Mesures (étapes 6 et 7)

| Mesure | req/s | médiane | p95 |
|---|---|---|---|
| Modèle chargé une seule fois | 10 | 95,6 ms | 128,8 ms |
| Modèle rechargé à chaque appel | 2 | 464,8 ms | 750,4 ms |
| 1 processus, 20 clients | 9 | 1847,0 ms | 3748,9 ms |
| 2 processus, 20 clients | 17 | 1111,7 ms | 2060,7 ms |

Mesures faites sur mon poste, avec d'autres programmes ouverts : les rapports comptent plus que les valeurs.

## Sécurité (étapes 9 à 16)

| Pratique | Attaque | Brouillon | Version sécurisée |
|---|---|---|---|
| 1 HTTPS | espion | clé `admin` et dossier client lus en clair | octets chiffrés, rien de lisible |
| 2 Clé d'API | dictionnaire | trouvée en 11 essais | 14 essais, 14 refus (401) |
| 3 Secrets | `docker history` | clé visible dans l'image | rien dans l'image |
| 4 Validation | entrées piégées | 3 réponses 200 absurdes, 3 erreurs 500 | 6 refus (422) |
| 5 Limite de débit | 100 requêtes | 100 acceptées | 60 acceptées, 40 refus (429) |
| 6 Erreurs discrètes | montant = abc | trace Python, chemins et code | 422 avec le champ en cause |
| 7 Sans privilèges | `touch` dans `models/` | root, fichier créé | utilisateur `app`, « Permission denied » |
| 8 Journal | lecture des logs | clé et dossier client écrits | identifiant, version, probabilité, durée |
