
from pydantic import BaseModel, Field
from typing import Any


class DefectDetection(BaseModel):
    class_id: int
    class_name: str
    confidence: float = Field(ge=0.0, le=1.0)
    bounding_box: list[float]


class InspectionReport(BaseModel):
    report_id: str
    image_name: str
    inspection_time: str
    overall_status: str
    total_defects: int
    defects: list[DefectDetection] = []
    patchcore_status: str = "pending_integration"
