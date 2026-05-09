# routes.py
from fastapi import APIRouter, Depends
from . import schemas, models
from sqlalchemy.orm import Session
from ..settings import settings
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

router = APIRouter()

engine = create_engine(settings.DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@router.post('/patients', response_model=schemas.PatientOut)
def create_patient(patient: schemas.PatientCreate, db: Session = Depends(SessionLocal)):
    db_patient = models.Patient(**patient.dict())
    db.add(db_patient)
    db.commit()
    db.refresh(db_patient)
    return db_patient
