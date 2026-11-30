import aio_pika
import logging

from app.config import rabbit_settings
from aio_pika.exceptions import AMQPConnectionError
from contextlib import asynccontextmanager

logger = logging.getLogger("__name__")

@asynccontextmanager
async def connect_rabbitmq():
    connection = await aio_pika.connect_robust(
        host = rabbit_settings.rabbitmq_host,
        port = rabbit_settings.rabbitmq_port,
        login = rabbit_settings.rabbitmq_user,
        password = rabbit_settings.rabbitmq_pass,
        virtualhost = rabbit_settings.rabbitmq_vhost
    )
    try:
        yield connection

    # except AMQPConnectionError:
    #     logger.exception("Error while connecting to rabbitmq", )
    #     raise
    finally: 
        await connection.close()
        logger.info("RabbitMQ connection closed")