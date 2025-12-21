from pydantic import BaseModel
from typing import Optional

class DocumentKYC(BaseModel):
    id: int
    document_id: int
    image_path: str
    status: str

class StatusUpdate(BaseModel):
    status: str