from fastapi import FastAPI
from .routes import patient, appointment
from .dependencies import get_db
from sqlalchemy.orm import Session

app = FastAPI(title='Obstetrics Clinic API')

app.include_router(patient.router, prefix='/patients', tags=['patients'])
app.include_router(appointment.router, prefix='/appointments', tags=['appointments'])

@app.on_event('startup')
async def startup_event():
    # Create tables if not exist
    from .models import Base, engine
    Base.metadata.create_all(bind=engine)

@app.get('/')
async def read_root():
    return {'message': 'Welcome to Obstetrics Clinic API'}
