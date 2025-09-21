# Cookie Cutter : Django + Celery Worker + Celery Beat

## Installation

### Setup python virtual environment

In the project root folder

```bash
python -m venv venv
source venv/bin/activate # Unix
"venv/Scripts/activate.bat" # Windows
pip install uv
uv pip install -r requirements.txt
```

### Start the app

```bash
docker compose up --build -d --force-recreate
```

For the moment the celery beat is badly configured, so after everything started, I recommand using this command to start the celery properly

```bash
docker compose restart celery-beat
```

### Stop the app

```bash
docker compose down -v
```

### Environment template file

The .env file allow you to load an environment for your app
```shell
DEBUG=True
CONSOLE_LOG_LEVEL=INFO

SECRET_KEY=mykey

POSTGRES_DB=mydatabase
POSTGRES_USER=myuser
POSTGRES_PASSWORD=mypassword
POSTGRES_HOST=localhost
POSTGRES_PORT=5432

CELERY_BROKER_URL=redis://localhost:6379/0
```

### Create an user

```bash
docker compose exec app python manage.py createsuperuser
```

## Développement

- Formatage : `black`, `isort`
- Lint : `flake8`
- Pre-commit :  
  ```sh
  pre-commit install
  ```s