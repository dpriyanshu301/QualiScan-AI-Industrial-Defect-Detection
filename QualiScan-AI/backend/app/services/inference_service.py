
from app.services.detection_service import detection_service
from app.services.device import DEVICE


class InferenceService:
    def run_inspection(self, image_path: str) -> dict:
        """
        Run the current YOLO inspection pipeline.
        PatchCore will be integrated after model training.
        """
        results = detection_service.detect_defects(image_path)

        return {
            "device": DEVICE,
            "image": image_path,
            "detections": results["yolo_detections"],
            "total_detections": len(results["yolo_detections"]),
            "status": results["overall_status"],
            "patchcore_status": "pending_integration",
        }


inference_service = InferenceService()
