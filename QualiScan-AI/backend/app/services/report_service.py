
from datetime import datetime, timezone


def generate_inspection_report(
    image_name: str,
    detection_results: dict,
) -> dict:
    """Generate a structured industrial inspection report."""

    detections = detection_results.get("yolo_detections", [])

    return {
        "report_id": f"QS-{datetime.now(timezone.utc).strftime('%Y%m%d%H%M%S%f')}",
        "image_name": image_name,
        "inspection_time": datetime.now(timezone.utc).isoformat(),
        "overall_status": detection_results.get(
            "overall_status",
            "unknown",
        ),
        "total_defects": len(detections),
        "defects": detections,
        "patchcore_status": detection_results.get(
            "patchcore_status",
            "pending_integration",
        ),
    }
