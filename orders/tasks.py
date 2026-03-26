import logging

from celery import shared_task

logger = logging.getLogger(__name__)


@shared_task
def log_order_created(order_id, user_id, product_id):
    logger.info(
        f"Order created asynchronously: order_id={order_id}, user_id={user_id}, product_id={product_id}"
    )
    return {
        "order_id": order_id,
        "user_id": user_id,
        "product_id": product_id,
    }