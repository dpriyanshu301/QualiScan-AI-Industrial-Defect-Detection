
from fastapi import APIRouter, HTTPException, Query

from app.services.database_service import database_service

router = APIRouter(prefix="/api/reports", tags=["Inspection Reports"])


@router.get("/")
def get_reports(limit: int = Query(default=50, ge=1, le=200)):
    reports = database_service.get_reports(limit=limit)

    return {
        "total": len(reports),
        "reports": reports,
    }


@router.get("/{report_id}")
def get_report(report_id: str):
    reports = database_service.get_reports(limit=200)

    for report in reports:
        if report.get("report_id") == report_id:
            return report

    raise HTTPException(
        status_code=404,
        detail="Inspection report not found",
    )
