# Synthèse : Prefect, Node-RED et CI (TP 7)

| Critere                  | Prefect                         | Node-RED                          | CI (GitHub Actions / GitLab CI) |
|--------------------------|---------------------------------|-----------------------------------|---------------------------------|
| Declencheur              | planification cron, UI, API     | evenement : bouton, minuterie, erreur | commit, pull request          |
| Qui peut le modifier     | developpeur (code Python)       | tout utilisateur de l'interface   | developpeur (YAML versionne)    |
| En cas d'echec           | tache en rouge, reessais, logs  | noeud catch, alerte, journal      | build rouge, merge bloque       |
| Versionnement            | fichier .py dans Git            | export JSON a committer a la main | fichier YAML dans Git           |
| Type de tache adapte     | traitements recurrents en Python | integration / surveillance sans code | valider le code a chaque modification |

Conclusion : Prefect execute et surveille les traitements recurrents ecrits en Python ;
Node-RED branche ces traitements sur des evenements sans code ; une chaine CI valide le code
a chaque modification. Les trois sont complementaires.
