from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List
from database import get_db
import app.services.workshop_service as ws_service
from app.schemas.workshop_schema import (
    StudentCreateDTO, StudentResponse, WorkshopCreateDTO, WorkshopResponse, 
    RegistrationCreateDTO, RegistrationResponse, StudentWithWorkshopsResponse, WorkshopWithStudentsResponse
)

router = APIRouter(tags=["Workshop Management System"])


@router.post("/students", response_model=StudentResponse, status_code=status.HTTP_201_CREATED)
def create_student(data: StudentCreateDTO, db: Session = Depends(get_db)):
    return ws_service.create_student(db, data)

@router.get("/students", response_model=List[StudentResponse])
def get_students(db: Session = Depends(get_db)):
    return ws_service.get_all_students(db)


@router.post("/workshops", response_model=WorkshopResponse, status_code=status.HTTP_201_CREATED)
def create_workshop(data: WorkshopCreateDTO, db: Session = Depends(get_db)):
    return ws_service.create_workshop(db, data)

@router.get("/workshops", response_model=List[WorkshopResponse])
def get_workshops(db: Session = Depends(get_db)):
    return ws_service.get_all_workshops(db)

@router.get("/workshops/{id}", response_model=WorkshopResponse)
def get_workshop(id: int, db: Session = Depends(get_db)):
    return ws_service.get_workshop_by_id(db, id)


@router.post("/registrations", response_model=RegistrationResponse, status_code=status.HTTP_201_CREATED)
def register_workshop(data: RegistrationCreateDTO, db: Session = Depends(get_db)):
    return ws_service.create_registration(db, data)

@router.delete("/registrations/{id}")
def cancel_registration(id: int, db: Session = Depends(get_db)):
    return ws_service.cancel_registration(db, id)


@router.get("/students/{id}/workshops", response_model=StudentWithWorkshopsResponse)
def get_student_workshops(id: int, db: Session = Depends(get_db)):
    return ws_service.get_student_workshops(db, id)

@router.get("/workshops/{id}/students", response_model=WorkshopWithStudentsResponse)
def get_workshop_students(id: int, db: Session = Depends(get_db)):
    return ws_service.get_workshop_students(db, id)