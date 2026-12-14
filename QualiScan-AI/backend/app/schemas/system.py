
from pydantic import BaseModel


class DeviceStatus(BaseModel):
    device: str
    mps_available: bool
    cuda_available: bool


class HealthStatus(BaseModel):
    status: str
    application: str
