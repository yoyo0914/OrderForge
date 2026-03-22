import logging


logger = logging.getLogger(__name__)


def notify_order_created(order_id: str, customer_id: str) -> None:
    logger.info("Order created: order_id=%s customer_id=%s", order_id, customer_id)


def notify_order_cancelled(order_id: str, reason: str) -> None:
    logger.info("Order cancelled: order_id=%s reason=%s", order_id, reason)
