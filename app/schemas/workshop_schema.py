from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional

class StudentCreateDTO(BaseModel):
    student_code: str
    full_name: str
    email: str

class StudentResponse(BaseModel):
    id: int
    student_code: str
    full_name: str
    email: str
    status: str
    
    class Config:
        from_attributes = True


class WorkshopCreateDTO(BaseModel):
    title: str
    description: Optional[str] = None
    maximum_participants: int
    start_time: datetime

class WorkshopResponse(BaseModel):
    id: int
    title: str
    description: Optional[str]
    maximum_participants: int
    status: str
    start_time: datetime
    
    class Config:
        from_attributes = True


class RegistrationCreateDTO(BaseModel):
    student_id: int
    workshop_id: int

class RegistrationResponse(BaseModel):
    id: int
    student_id: int
    workshop_id: int
    registered_at: datetime
    
    class Config:
        from_attributes = True


class StudentWithWorkshopsResponse(BaseModel):
    student_id: int
    full_name: str
    workshops: List[WorkshopResponse]

class WorkshopWithStudentsResponse(BaseModel):
    workshop_id: int
    title: str
    students: List[StudentResponse]