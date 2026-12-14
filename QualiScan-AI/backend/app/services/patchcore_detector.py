
from pathlib import Path

import torch
from PIL import Image


class PatchCoreDetector:
    def __init__(self, model_path: str = "trained_models/patchcore"):
        self.model_path = Path(model_path)
        self.model = None

    def load_model(self):
        """
        PatchCore model loading will be connected
        after the Anomalib model is trained.
        """
        if not self.model_path.exists():
            raise FileNotFoundError(
                f"PatchCore model directory not found: {self.model_path}"
            )

        raise NotImplementedError(
            "PatchCore model integration will be added "
            "after training the Anomalib model."
        )

    def predict(self, image_path: str):
        if not Path(image_path).is_file():
            raise FileNotFoundError(f"Image not found: {image_path}")

        with Image.open(image_path) as image:
            image.verify()

        if self.model is None:
            self.load_model()

        # Anomaly score and localization will be returned
        # after the trained PatchCore model is integrated.
        return {
            "status": "model_not_integrated",
            "message": "Train and integrate PatchCore before prediction.",
        }

