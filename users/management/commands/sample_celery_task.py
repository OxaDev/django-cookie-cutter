import json

from django.core.management.base import BaseCommand
from django_celery_beat.models import IntervalSchedule, PeriodicTask


class Command(BaseCommand):
    help = "A script that create a sample celery task"

    def handle(self, *args, **kwargs):
        schedule, created = IntervalSchedule.objects.get_or_create(
            every=10,  # seconds
            period=IntervalSchedule.SECONDS,
        )

        PeriodicTask.objects.get_or_create(
            interval=schedule,
            name="Sample PeriodicTask 10s",
            task="users.tasks.sample.sample_periodic_task",
            args=json.dumps([]),
        )
