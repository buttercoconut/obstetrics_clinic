from pydantic import BaseModel, Field
from datetime import date, datetime
from typing import Optional

class PatientBase(BaseModel):
    name: str
    dob: date
    contact: str
    address: str
    pregnancy_info: Optional[str] = None

class PatientCreate(PatientBase):
    pass

class Patient(PatientBase):
    id: int
    class Config:
        orm_mode = True
