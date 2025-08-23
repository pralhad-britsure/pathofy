from pydantic import BaseModel
from typing import Optional, List
from enum import Enum


class StatusEnum(str, Enum):
    active = "Active"
    blacklisted = "Blacklisted"


class PathologistResponse(BaseModel):
    id: int
    full_name: Optional[str]
    professional_title: Optional[str]
    address: Optional[str]
    city: Optional[str]
    district: Optional[str]
    state: Optional[str]

    class Config:
        from_attributes = True

class PathologistBase(BaseModel):
    full_name: Optional[str] = None
    professional_title: Optional[str] = None
    address: Optional[str] = None
    city: Optional[str] = None
    district: Optional[str] = None
    state: Optional[str] = None
    pincode: Optional[str] = None
    current_practice_name: Optional[str] = None
    current_practice_address: Optional[str] = None
    contact_number: Optional[str] = None
    email: Optional[str] = None
    website: Optional[str] = None
    license_expiry_date: Optional[str] = None
    reg_number: Optional[str] = None
    reg_date: Optional[str] = None
    association_position: Optional[str] = None
    disciplinary_actions: Optional[str] = None
    status: Optional[str] = None
    professional_associations: Optional[str] = None

    class Config:
        from_attributes = True


class MatchResponse(BaseModel):
    base_record: PathologistBase
    matches: List[PathologistBase]
