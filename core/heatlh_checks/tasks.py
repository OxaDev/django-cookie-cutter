from celery import shared_task


@shared_task
def sample_task():
    print("Sample Celery task executed!")
    return "Sample task done"
