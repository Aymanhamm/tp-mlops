# TP 11 : projet fraude, modèle + API REST + applications web et mobile

## API (dossier `api/`, port 8000)

```powershell
cd api
uvicorn api.main:app --host 0.0.0.0 --port 8000 --env-file .env
```

ou dans un conteneur :

```powershell
docker build -t fraude-api:tp11 api
docker run -d --name fraude-tp11 -p 8000:8000 --env-file api/.env fraude-api:tp11
```

Le fichier `api/.env` n'est pas commité. Il faut le créer (voir `api/.env.exemple`) : il contient `API_KEY` et `ORIGINES_WEB`, les pages web autorisées à appeler l'API, séparées par des virgules. Après une modification, redémarrer l'API. Vérification : `python verifier_cors.py`.

## Applications web (depuis ce dossier)

```powershell
flask --app web_flask/app run --port 5000        # le modèle est dans le site
cd web_django ; python manage.py migrate
python manage.py runserver 8080                  # le site appelle l'API
```

Historique Django : http://localhost:8080/admin/ (après `python manage.py createsuperuser`).
Si 5000 ou 8080 est déjà occupé, changer le port dans la commande.

## Application mobile : Flutter (`app_fraude/`)

Adresse et clé de l'API : `lib/config.dart`.

```powershell
cd app_fraude
flutter pub get
dart run bin/essai.dart                          # teste la couche service sans écran
flutter run -d chrome --web-port 8082            # ou flutter run avec un émulateur
```

## Contrat

`POST /v1/predict`, en-tête `X-API-Key`

- envoi : `{montant, anciennete, freq_24h, nuit}`
- réponse : `{fraude, probabilite, version_modele, id_requete}`
- test : Mme Benali (1800, 30, 4, 1) donne la probabilité 0.8899

## Ports

8000 API, 5000 Flask, 8080 Django, 8082 Flutter web, 8998 serveur muet (`muet.py`)
