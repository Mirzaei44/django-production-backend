import logging

from celery import shared_task

logger = logging.getLogger(__name__)


@shared_task
def debug_product_task():
    return "celery is working"


@shared_task
def log_product_created(product_id, product_name):
    logger.info(f"Product created asynchronously: id={product_id}, name={product_name}")
    return {"product_id": product_id, "product_name": product_name}