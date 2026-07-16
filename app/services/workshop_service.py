from sqlalchemy.orm import Session, joinedload
from sqlalchemy.exc import SQLAlchemyError
from fastapi import HTTPException
from app.models.workshop_model import StudentModel, WorkshopModel, RegistrationModel
from app.schemas.workshop_schema import StudentCreateDTO, WorkshopCreateDTO, RegistrationCreateDTO
from datetime import datetime


def create_student(db: Session, data: StudentCreateDTO):
    if db.query(StudentModel).filter((StudentModel.student_code == data.student_code) | (StudentModel.email == data.email)).first():
        raise HTTPException(status_code=400, detail="Mã sinh viên hoặc email đã tồn tại")
    try:
        new_student = StudentModel(**data.model_dump())
        db.add(new_student)
        db.commit()
        db.refresh(new_student)
        return new_student
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Lỗi lưu sinh viên")

def get_all_students(db: Session):
    return db.query(StudentModel).all()


def create_workshop(db: Session, data: WorkshopCreateDTO):
    try:
        new_workshop = WorkshopModel(**data.model_dump())
        db.add(new_workshop)
        db.commit()
        db.refresh(new_workshop)
        return new_workshop
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Lỗi lưu workshop")

def get_all_workshops(db: Session):
    return db.query(WorkshopModel).all()

def get_workshop_by_id(db: Session, ws_id: int):
    ws = db.query(WorkshopModel).filter(WorkshopModel.id == ws_id).first()
    if not ws: 
        raise HTTPException(status_code=404, detail="Không tìm thấy workshop")
    return ws

def create_registration(db: Session, data: RegistrationCreateDTO):
    
    student = db.query(StudentModel).filter(StudentModel.id == data.student_id).first()
    if not student: 
        raise HTTPException(status_code=404, detail="Sinh viên không tồn tại")
    if student.status != "ACTIVE": raise HTTPException(status_code=400, detail="Sinh viên không hoạt động")

    workshop = db.query(WorkshopModel).filter(WorkshopModel.id == data.workshop_id).first()
    if not workshop: 
        raise HTTPException(status_code=404, detail="Workshop không tồn tại")
    if workshop.status != "UPCOMING": 
        raise HTTPException(status_code=400, detail="Workshop đã đóng hoặc đang diễn ra")
    if workshop.start_time < datetime.now(): 
        raise HTTPException(status_code=400, detail="Workshop đã quá hạn đăng ký")


    existing = db.query(RegistrationModel).filter_by(student_id=data.student_id, workshop_id=data.workshop_id).first()
    if existing: 
        raise HTTPException(status_code=400, detail="Bạn đã đăng ký workshop này rồi")

 
    current_count = db.query(RegistrationModel).filter_by(workshop_id=data.workshop_id).count()
    if current_count >= workshop.maximum_participants:
        raise HTTPException(status_code=400, detail="Workshop đã đủ người")


    try:
        reg = RegistrationModel(student_id=data.student_id, workshop_id=data.workshop_id)
        db.add(reg)
        db.commit()
        db.refresh(reg)
        return reg
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Lỗi hệ thống khi đăng ký")

def cancel_registration(db: Session, reg_id: int):
    reg = db.query(RegistrationModel).filter(RegistrationModel.id == reg_id).first()
    if not reg: 
        raise HTTPException(status_code=404, detail="Không tìm thấy thông tin đăng ký")
    try:
        db.delete(reg)
        db.commit()
        return {"detail": "Hủy đăng ký thành công"}
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Lỗi khi hủy đăng ký")


def get_student_workshops(db: Session, student_id: int):
    student = db.query(StudentModel).options(joinedload(StudentModel.registrations).joinedload(RegistrationModel.workshop)).filter(StudentModel.id == student_id).first()
    if not student: 
        raise HTTPException(status_code=404, detail="Sinh viên không tồn tại")
    workshops = [reg.workshop for reg in student.registrations]
    return {"student_id": student.id, "full_name": student.full_name, "workshops": workshops}

def get_workshop_students(db: Session, workshop_id: int):
    ws = db.query(WorkshopModel).options(joinedload(WorkshopModel.registrations).joinedload(RegistrationModel.student)).filter(WorkshopModel.id == workshop_id).first()
    if not ws: 
        raise HTTPException(status_code=404, detail="Workshop không tồn tại")
    students = [reg.student for reg in ws.registrations]
    return {"workshop_id": ws.id, "title": ws.title, "students": students}