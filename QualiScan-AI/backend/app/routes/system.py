
from fastapi import APIRouter

from app.services.device import get_device_info

router = APIRouter(prefix="/api/system", tags=["System"])


@router.get("/device")
def device_status():
    return {
        "message": "QualiScan AI compute device information",
        **get_device_info(),
    }


@router.get("/version")
def version():
    return {
        "application": "QualiScan AI",
        "backend": "FastAPI",
        "ai_framework": "PyTorch + Ultralytics",
    }

