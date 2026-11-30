from pydantic import BaseModel

class UploadedFile(BaseModel):
    filename : str
    folder : str

    