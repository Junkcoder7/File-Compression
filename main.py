import logging

from contextlib import asynccontextmanager
from fastapi import FastAPI 
from app.router import upload

from app.messaging.rabbitmq_conn import connect_rabbitmq
from logger_config import setup_logging
from app.config import rabbit_settings

setup_logging("producer")

QUEUE_NAME = rabbit_settings.queue_name

logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        logger.info("Initializing RabbitMQ connection...")
        async with connect_rabbitmq() as connection: 

            channel = await connection.channel()

            logger.info("RabbitMQ Channel established successfully")

            await channel.declare_queue(
                QUEUE_NAME,
                durable = True,
            )

            logger.info("Queue '%s' declared successfully with durable = True", QUEUE_NAME)

            app.state.rabbitmq = connection
            app.state.rabbit_channel = channel

            logger.info("Application lifespan startup complete. Yielding control...")

            yield
    except Exception:
        logger.exception("Failed to initialize RabbitMQ during application startup.")
        raise

    finally:
        logger.info("Application lifespan shutting down. Cleaning up RabbitMQ resources")

app = FastAPI(lifespan = lifespan)
app.include_router(upload.router)
