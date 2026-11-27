# OcéanView

Application web d'analyse et de visualisation d'indicateurs océanographiques en Europe : température de surface (SST), salinité (SSS) et chlorophylle-a, à partir de données [Copernicus Marine](https://marine.copernicus.eu/).

> **English summary.** A Flask and MySQL web app to explore ocean indicators (sea surface temperature, salinity, chlorophyll-a) over European waters, with interactive Leaflet maps, Plotly charts, user accounts, favourites and an admin dashboard. Team university project.

![Accueil](docs/captures/home.jpg)

## Contexte

SAÉ 3.01, BUT Informatique 2e année, IUT de Créteil-Vitry (UPEC), 2025-2026.

## Équipe

Groupe FI2C : Ariles Dadi, Leo Vang, Kajan Arulnathan, Idriss Haroussi, Enock (Ekoué) Kuevi.

## Mon rôle

J'ai tenu un rôle important et j'ai été très sollicité sur ce projet : collecte, traitement, filtrage, structuration et visualisation des données (Python, pandas, Plotly). L'application est un travail d'équipe.

La base utilisée par le projet comptait plus de 17 millions de mesures sur environ 200 000 points géographiques.

## Fonctionnalités

- Carte par indicateur, zone (Europe, Manche, Atlantique, Méditerranée) et période, en carte d'intensité ou en regroupements
- Graphiques d'évolution, de comparaison et de distribution
- Export CSV et PDF
- Comptes utilisateurs, favoris, formulaire d'avis
- Tableau de bord d'administration : utilisateurs, journal d'actions, avis

## Stack

Python, Flask (Blueprints), Flask-Login, Flask-Caching, MySQL, JavaScript, Leaflet, Plotly.js, HTML/CSS. Collecte : `copernicusmarine`, pandas.

## Architecture

```
app/
  controllers/   routes web, API JSON, authentification
  models/        connexion MySQL et requêtes
  templates/     pages Jinja
  static/        CSS, JavaScript (carte, graphiques), logo
archive/         service de collecte Copernicus (version intermédiaire, non branché)
db/schema.sql    structure des tables, sans données
```

La version finale lit les mesures dans MySQL. `archive/copernicus_service.py` provient d'une version intermédiaire qui interrogeait directement Copernicus.

## Lancement

Prérequis : Python 3, MySQL, une base `oceanview`.

```bash
python -m venv .venv
.venv\Scripts\activate      # Linux / macOS : source .venv/bin/activate
pip install -r requirements.txt
mysql -u root -p oceanview < db/schema.sql
```

Définissez les variables listées dans `.env.example` dans votre terminal (le code ne lit pas de fichier `.env`), puis :

```bash
python run.py
```

L'application écoute sur http://127.0.0.1:5001.

Les mesures ne sont pas fournies (volume important) : la base doit être alimentée avant que la carte et les graphiques affichent quelque chose. La table `avis`, utilisée par le code, n'est pas incluse dans le schéma disponible.

Attention : `archive/copernicus_service.py` supprime le fichier local d'identifiants `~/.copernicusmarine/.copernicusmarine-credentials` avant de se connecter.

## Captures

Prises sur une version de développement, qui peut différer légèrement du code publié.

| À propos | Carte | Connexion |
|---|---|---|
| ![À propos](docs/captures/about.jpg) | ![Carte](docs/captures/map.jpg) | ![Connexion](docs/captures/login.jpg) |

## Limites connues

Projet pédagogique, non destiné à un déploiement en l'état :

- les mots de passe sont enregistrés sans hachage ;
- les formulaires n'ont pas de protection CSRF ;
- `run.py` active le mode debug ;
- les mesures ne sont pas fournies.

## Droits

Projet réalisé en équipe dans le cadre d'une formation, publié avec l'accord des coéquipiers. Aucune licence n'est accordée : les droits restent à ses auteurs. Pour toute réutilisation, contactez-les.

Données : programme Copernicus Marine Service, soumises à ses conditions d'utilisation.

## Contact

Enock KUEVI : enock.kuevi@gmail.com
