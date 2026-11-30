import aio_pika
import logging

from aio_pika.abc import AbstractChannel
from aio_pika.exceptions import AMQPChannelError

from app.config import rabbit_settings
from app.schemas.upload import UploadedFile

logger = logging.getLogger(__name__)

QUEUE_NAME = rabbit_settings.queue_name

async def publish_file_uploaded(channel : AbstractChannel, info : UploadedFile) -> None:
    try:
        message = aio_pika.Message(
            body = info.model_dump_json().encode(),
            content_type = "application/json",
            delivery_mode = aio_pika.DeliveryMode.PERSISTENT,
        )
        await channel.default_exchange.publish(
            message,
            routing_key = QUEUE_NAME,
        )
        logger.info("sending to the RabbitMQ Queue")

    except AMQPChannelError:
        logger.exception("failed to publish %s", channel)