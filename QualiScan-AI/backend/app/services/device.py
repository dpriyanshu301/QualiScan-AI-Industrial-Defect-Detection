
import torch


def get_device() -> str:
    """
    Select the best available device:
    Apple Silicon MPS, CUDA, or CPU.
    """
    if torch.backends.mps.is_available():
        return "mps"

    if torch.cuda.is_available():
        return "cuda"

    return "cpu"


DEVICE = get_device()


def get_device_info() -> dict:
    return {
        "device": DEVICE,
        "mps_available": torch.backends.mps.is_available(),
        "cuda_available": torch.cuda.is_available(),
    }
