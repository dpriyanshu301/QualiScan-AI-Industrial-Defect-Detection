
from pathlib import Path

from PIL import Image, ImageOps


def process_image(
    image_path: str,
    output_size: tuple[int, int] = (640, 640),
) -> Image.Image:
    """
    Open, correct orientation, convert to RGB,
    and resize an industrial inspection image.
    """
    path = Path(image_path)

    if not path.exists():
        raise FileNotFoundError(f"Image not found: {image_path}")

    with Image.open(path) as image:
        image = ImageOps.exif_transpose(image)
        image = image.convert("RGB")
        image = ImageOps.pad(image, output_size)

    return image


def get_image_info(image_path: str) -> dict:
    """Return basic image metadata."""
    with Image.open(image_path) as image:
        return {
            "width": image.width,
            "height": image.height,
            "format": image.format,
            "mode": image.mode,
        }
