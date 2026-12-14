
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings

from app.routes.upload import router as upload_router
from app.routes.detection import router as detection_router
from app.routes.reports import router as reports_router
from app.routes.system import router as system_router
from app.routes.inference import router as inference_router


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="AI-powered industrial defect detection and classification",
    debug=settings.DEBUG,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {
        "message": "Welcome to QualiScan AI",
        "version": settings.APP_VERSION,
        "status": "running",
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "application": settings.APP_NAME,
    }


app.include_router(upload_router)
app.include_router(detection_router)
app.include_router(reports_router)
app.include_router(system_router)
app.include_router(inference_router)
