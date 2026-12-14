
from io import BytesIO
from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, File, HTTPException, UploadFile
from PIL import Image, UnidentifiedImageError

from app.config import settings

router = APIRouter(prefix="/api/upload", tags=["Image Upload"])

UPLOAD_DIR = Path(settings.UPLOAD_DIR)
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

ALLOWED_FORMATS = {"JPEG", "PNG", "WEBP"}
MAX_FILE_SIZE = 10 * 1024 * 1024


@router.post("/")
async def upload_image(file: UploadFile = File(...)):
    if not file.filename:
        raise HTTPException(status_code=400, detail="Filename is required")

    content = await file.read()

    if not content:
        raise HTTPException(status_code=400, detail="Image is empty")

    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(status_code=413, detail="Maximum file size is 10 MB")

    try:
        image = Image.open(BytesIO(content))
        image.verify()

        if image.format not in ALLOWED_FORMATS:
            raise HTTPException(
                status_code=415,
                detail="Only JPEG, PNG and WEBP images are supported",
            )

    except UnidentifiedImageError:
        raise HTTPException(status_code=400, detail="Invalid image file")
    except OSError:
        raise HTTPException(status_code=400, detail="Unable to read image file")

    extension = {
        "JPEG": ".jpg",
        "PNG": ".png",
        "WEBP": ".webp",
    }[image.format]

    filename = f"{uuid4().hex}{extension}"
    file_path = UPLOAD_DIR / filename
    file_path.write_bytes(content)

    return {
        "message": "Image uploaded successfully",
        "filename": filename,
        "size_bytes": len(content),
        "image_path": str(file_path),
    }
