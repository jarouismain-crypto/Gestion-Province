# Gestion Province

Application Django de suivi des projets et des tâches par division et par service. Elle comprend un tableau de bord, un historique des tâches et une interface d’administration.

## Installation locale sous Windows

Depuis le dossier du projet avec Python 3.12 installé, exécutez les commandes suivantes dans PowerShell.

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe manage.py migrate
.venv\Scripts\python.exe manage.py createsuperuser
.venv\Scripts\python.exe manage.py runserver
```

Ouvrez http://127.0.0.1:8000/ et connectez-vous avec le compte créé. La base SQLite est créée localement. La clé locale est générée au premier démarrage si la variable DJANGO_SECRET_KEY est absente.
