from sqlalchemy import create_engine, Column, Integer, String, Date, ForeignKey, DateTime, Text
from sqlalchemy.orm import declarative_base, relationship, sessionmaker
from .settings import settings

engine = create_engine(settings.DATABASE_URL, echo=False)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Patient model
class Patient(Base):
    __tablename__ = 'patients'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    dob = Column(Date, nullable=False)
    contact = Column(String, nullable=False)
    address = Column(String, nullable=False)
    pregnancy_info = Column(Text)
    # relationships
    appointments = relationship('Appointment', back_populates='patient')
    examinations = relationship('Examination', back_populates='patient')
    consultations = relationship('Consultation', back_populates='patient')
    pregnancies = relationship('Pregnancy', back_populates='patient')

# Doctor model
class Doctor(Base):
    __tablename__ = 'doctors'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    specialty = Column(String)
    contact = Column(String)
    appointments = relationship('Appointment', back_populates='doctor')
    consultations = relationship('Consultation', back_populates='doctor')

# Appointment model
class Appointment(Base):
    __tablename__ = 'appointments'
    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey('patients.id'))
    doctor_id = Column(Integer, ForeignKey('doctors.id'))
    scheduled_at = Column(DateTime, nullable=False)
    status = Column(String, default='scheduled')
    patient = relationship('Patient', back_populates='appointments')
    doctor = relationship('Doctor', back_populates='appointments')

# Examination model
class Examination(Base):
    __tablename__ = 'examinations'
    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey('patients.id'))
    exam_type = Column(String, nullable=False)
    result = Column(Text)
    exam_date = Column(DateTime)
    patient = relationship('Patient', back_populates='examinations')

# Consultation model
class Consultation(Base):
    __tablename__ = 'consultations'
    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey('patients.id'))
    doctor_id = Column(Integer, ForeignKey('doctors.id'))
    content = Column(Text)
    consultation_date = Column(DateTime)
    patient = relationship('Patient', back_populates='consultations')
    doctor = relationship('Doctor', back_populates='consultations')

# Pregnancy model
class Pregnancy(Base):
    __tablename__ = 'pregnancies'
    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey('patients.id'))
    week = Column(Integer)
    ultrasound_result = Column(Text)
    patient = relationship('Patient', back_populates='pregnancies')

# Examination model for other tests
# (already defined above)
