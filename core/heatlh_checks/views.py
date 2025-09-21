from django_celery_beat.models import IntervalSchedule, PeriodicTask
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from core.heatlh_checks.tasks import sample_task


class HealthCheckViewSet(viewsets.GenericViewSet):
    @action(detail=False, methods=["post"], url_path="launch-celery-task")
    def launch_celery_task(self, request):
        result = sample_task.delay()
        return Response({"task_id": result.id, "status": "started"})

    @action(detail=False, methods=["post"], url_path="create-periodic-task")
    def create_periodic_task(self, request):
        schedule, _ = IntervalSchedule.objects.get_or_create(every=10, period=IntervalSchedule.SECONDS)
        task = PeriodicTask.objects.create(
            interval=schedule,
            name="Sample periodic task",
            task="core.heatlh_checks.tasks.sample_task",
        )
        return Response({"periodic_task_id": task.id, "status": "created"})
