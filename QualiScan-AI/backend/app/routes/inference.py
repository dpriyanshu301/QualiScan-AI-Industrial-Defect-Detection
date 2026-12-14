
from pathlib import Path

from fastapi import APIRouter, HTTPException

from app.services.inference_service import inference_service

router = APIRouter(
    prefix="/api/inference",
    tags=["AI Inference"],
)


@router.post("/{filename}")
def run_inference(filename: str):
    upload_dir = Path("uploads").resolve()
    image_path = (upload_dir / filename).resolve()

    if image_path.parent != upload_dir or not image_path.is_file():
        raise HTTPException(
            status_code=404,
            detail="Uploaded image not found",
        )

    try:
        return inference_service.run_inspection(str(image_path))

    except FileNotFoundError as error:
        raise HTTPException(status_code=503, detail=str(error))

    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))
