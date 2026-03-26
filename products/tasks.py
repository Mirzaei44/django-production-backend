from celery import shared_task


@shared_task
def debug_product_task():
    return "celery is working"