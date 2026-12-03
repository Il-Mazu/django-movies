# Django Movies API

Backend Django REST Framework per la gestione di film e canali streaming.

## Avvio in locale

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Documentazione Swagger disponibile su `http://localhost:8000/api/v1/schema/swagger-ui/`.
