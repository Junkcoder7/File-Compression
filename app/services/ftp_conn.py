import aioftp
from contextlib import asynccontextmanager
from app.config import ftp_settings

@asynccontextmanager
async def ftp_connect():

    async with aioftp.Client.context(
        host = ftp_settings.ftp_host,
        port = ftp_settings.ftp_port,
        user = ftp_settings.ftp_user,
        password = ftp_settings.ftp_pass,
    ) as client:

        yield client