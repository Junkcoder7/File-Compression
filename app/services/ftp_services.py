import os
import logging
import posixpath

from fastapi import UploadFile

from app.services.ftp_conn import ftp_connect
from app.config import ftp_settings
from app.schemas.upload import UploadedFile

logger = logging.getLogger(__name__)

REMOTE_DIR = ftp_settings.base_dir

def remote_path(name:str) -> str:
    return posixpath.join(REMOTE_DIR, os.path.basename(name))

async def upload_one(file : UploadFile) -> UploadedFile:
    name = os.path.basename(file.filename)
    async with ftp_connect() as client:
        async with client.upload_stream(remote_path(name)) as stream:
            while chunk := await file.read(64*1024):
                await stream.write(chunk)
    logger.info("file sent to filezilla")
    return UploadedFile(filename = name, folder = REMOTE_DIR)