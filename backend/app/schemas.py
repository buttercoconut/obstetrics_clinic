# schemas.py
from pydantic import BaseModel
from datetime import date

class PatientCreate(BaseModel):
    name: str
    dob: date
    contact: str = None
    address: str = None
    pregnancy_info: str = None

class PatientOut(PatientCreate):
    id: int

    class Config:
        orm_mode = True
