from fastapi import FastAPI
from database import Base, engine

from app.models.workshop_model import StudentModel, WorkshopModel, RegistrationModel
from app.routers.workshop_router import router as workshop_router

app = FastAPI(
    title="Hệ thống Quản lý Workshop Sinh Viên"
    )

Base.metadata.create_all(bind=engine)

app.include_router(workshop_router)

@app.get("/")
def get_root():
    return "Hệ thống Workshop đang hoạt động!"