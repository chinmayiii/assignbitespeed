from pydantic import BaseModel
from typing import List, Optional


class IdentifyRequest(BaseModel):
    email: Optional[str] = None
    phno: Optional[str] = None


class ContactResponse(BaseModel):
    primContId: int
    emails: List[str]
    phno: List[str]
    secContIds: List[int]


class IdentifyResponse(BaseModel):
    contact: ContactResponse
