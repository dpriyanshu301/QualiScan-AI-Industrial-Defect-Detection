
from pydantic import BaseModel


class ImageUploadResponse(BaseModel):
    message: str
    filename: str
    size_bytes: int
    image_path: str
