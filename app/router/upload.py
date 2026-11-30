import logging

from fastapi import APIRouter, UploadFile, File, Request

from app.services.ftp_services import upload_one
from app.messaging.messanger import publish_file_uploaded

logger = logging.getLogger("__name__")

router = APIRouter(prefix = "/ftp", tags = ["uploads"])

@router.post("/upload")
async def upload_file(request : Request,
                      file : UploadFile = File(...)):
    info = await upload_one(file)

    channel = request.app.state.rabbit_channel

    await publish_file_uploaded(
        channel,
        info,
    )
    logger.info("sending the channel and info data to rabbitmq")

    return{
        "filename" : info.filename,
        "folder" : info.folder
    }
