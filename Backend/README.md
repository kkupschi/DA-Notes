# DANotes Backend

Django REST Framework backend for the DANotes Angular frontend
([da_notes_frontend_teilnehmer](https://github.com/Developer-Akademie-AA/da_notes_frontend_teilnehmer)).

## Projektstruktur

```
DANotes/
├── Frontend/          Angular-App
└── Backend/
    ├── env/           virtuelle Umgebung (nicht im Repo)
    ├── core/          Projekt-Konfiguration (settings, urls, wsgi, asgi)
    ├── notes_app/     App mit Note-Modell, Serializer, ViewSet
    └── manage.py
```

## API

Base URL: `http://127.0.0.1:8000/notes/`

| Method | URL             | Beschreibung           |
| ------ | --------------- | ---------------------- |
| GET    | `/notes/`       | Alle Notizen auflisten |
| POST   | `/notes/`       | Notiz anlegen          |
| PUT    | `/notes/{id}/`  | Notiz aktualisieren    |
| DELETE | `/notes/{id}/`  | Notiz löschen          |

### Note-Modell

```json
{
  "id": 1,
  "title": "string",
  "content": "string",
  "marked": false,
  "trash": false
}
```

`title` und `content` sind Textfelder, `marked` und `trash` sind Booleans.

## Setup

```powershell
cd Backend
python -m venv env
.\env\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Der Server läuft dann auf `http://127.0.0.1:8000/` — genau auf dem Endpoint,
den das Frontend in `note-list.service.ts` erwartet. CORS ist für die lokale
Entwicklung aktiviert (`CORS_ALLOW_ALL_ORIGINS = True`).
