import os

from celery import Celery

from core import settings

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "core.settings")

app = Celery("core")
app.config_from_object("django.conf:settings", namespace="CELERY")
app.autodiscover_tasks(["core.heatlh_checks", *settings.INSTALLED_APPS])
