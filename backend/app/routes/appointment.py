from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..dependencies import get_db
from ..models import Patient, Appointment
from ..schemas import patient as patient_schema, appointment as appointment_schema

router = APIRouter()

@router.post('/', response_model=appointment_schema.Appointment)
def create_appointment(appointment: appointment_schema.AppointmentCreate, db: Session = Depends(get_db)):
    db_patient = db.query(Patient).filter(Patient.id == appointment.patient_id).first()
    if not db_patient:
        raise HTTPException(status_code=404, detail='Patient not found')
    db_appointment = Appointment(**appointment.dict())
    db.add(db_appointment)
    db.commit()
    db.refresh(db_appointment)
    return db_appointment

@router.get('/', response_model=list[appointment_schema.Appointment])
def list_appointments(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    appointments = db.query(Appointment).offset(skip).limit(limit).all()
    return appointments
