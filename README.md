# Gestion Province

**Suivi des projets et des tâches par division**

Pour préparer un point d’avancement, un responsable peut repérer les tâches en retard, retrouver la personne chargée de chacune et consulter les dernières modifications. Chaque projet est rattaché à une division et regroupe ses propres tâches.

## Repères pour le suivi

| Espace | Ce que l’on peut y faire |
| --- | --- |
| Tableau de bord · `/` | Consulter les compteurs de tâches en attente, en cours, terminées et en retard. |
| Projets · `/projets/` | Rechercher un projet, désigner un responsable et fixer les dates de début et de fin. |
| Tâches · `/taches/` | Affecter une tâche, choisir sa priorité et filtrer la liste par statut. |
| Administration · `/admin/` | Gérer les divisions, les services et les comptes utilisateurs. |

Une tâche est **en retard** si son échéance est passée et que son statut est différent de *Terminée*. Une tâche bloquée peut donc aussi être en retard.

## Installation locale

Avec Git et Python 3.12, exécutez ces commandes dans PowerShell.

```powershell
git clone https://github.com/jarouismain-crypto/Gestion-Province.git
cd Gestion-Province
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py createsuperuser
.\.venv\Scripts\python.exe manage.py runserver
```

Ouvrez [localhost:8000](http://127.0.0.1:8000/). Pour relancer le serveur, seule la dernière commande est nécessaire.

## Première utilisation

1. Connectez-vous à [l’administration Django](http://127.0.0.1:8000/admin/) avec le compte créé par `createsuperuser`. Ajoutez une division de test.
2. Dans [Projets](http://127.0.0.1:8000/projets/), créez le projet *Inventaire du matériel* et rattachez-le à cette division.
3. Dans [Tâches](http://127.0.0.1:8000/taches/), créez *Vérifier les postes de travail*, affectez-la à votre compte et fixez une échéance.
4. Passez la tâche de *En attente* à *En cours*. Après l’enregistrement, l’historique indique l’auteur, la date et les champs modifiés.

## Architecture

- [Modèles](management/models.py) — relations entre divisions, services, utilisateurs, projets, tâches et historique.
- [Vues](management/views.py) — calcul des indicateurs, recherche et enregistrement des changements.
- [Formulaires](management/forms.py) — saisie des projets et des tâches avec Django ModelForm.
- [Gabarits](templates/) et [ressources statiques](static/) — pages HTML, styles CSS et aide interactive en JavaScript.

La base SQLite est créée par les migrations. En l’absence de `DJANGO_SECRET_KEY`, Django utilise une clé générée localement dans `.django-key`. Gardez ce fichier et les données administratives hors du dépôt.
