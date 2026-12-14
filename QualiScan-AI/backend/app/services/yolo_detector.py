
from pathlib import Path

from ultralytics import YOLO

from app.config import settings
from app.services.device import DEVICE


class YOLODetector:
    def __init__(self, model_path: str | None = None):
        if model_path is None:
            model_path = str(
                Path(settings.MODEL_DIR) / "qualiscan_yolo.pt"
            )

        self.model_path = Path(model_path)
        self.model = None

    def load_model(self):
        if not self.model_path.exists():
            raise FileNotFoundError(
                f"YOLO model not found: {self.model_path}"
            )

        self.model = YOLO(str(self.model_path))
        return self.model

    def predict(self, image_path: str, confidence: float | None = None):
        if self.model is None:
            self.load_model()

        if confidence is None:
            confidence = settings.CONFIDENCE_THRESHOLD

        results = self.model.predict(
            source=image_path,
            conf=confidence,
            device=DEVICE,
            verbose=False,
        )

        detections = []

        for result in results:
            for box in result.boxes:
                class_id = int(box.cls[0].item())

                detections.append({
                    "class_id": class_id,
                    "class_name": result.names[class_id],
                    "confidence": round(float(box.conf[0].item()), 4),
                    "bounding_box": [
                        round(float(value), 2)
                        for value in box.xyxy[0].tolist()
                    ],
                })

        return detections
