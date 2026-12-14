
from fastapi import APIRouter, HTTPException
from pathlib import Path

from app.services.detection_service import detection_service
from app.services.report_service import generate_inspection_report

router = APIRouter(prefix="/api/detection", tags=["Defect Detection"])


@router.post("/{filename}")
def detect_defects(filename: str):
    upload_dir = Path("uploads").resolve()
    image_path = (upload_dir / filename).resolve()

    if image_path.parent != upload_dir or not image_path.is_file():
        raise HTTPException(
            status_code=404,
            detail="Uploaded image not found",
        )

    try:
        results = detection_service.detect_defects(str(image_path))

        report = generate_inspection_report(
            image_name=filename,
            detection_results=results,
        )

        return report

    except FileNotFoundError as error:
        raise HTTPException(status_code=503, detail=str(error))
    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))
