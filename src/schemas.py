from datetime import date

from pydantic import BaseModel, Field

class ClassroomCreate(BaseModel):
    name: str = Field(min_length=1, max_length=20)
    teacher_id: int | None = Field(default=None, gt=0)

class ClassroomUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=20)
    teacher_id: int | None = Field(default=None, gt=0)

class Classroom(BaseModel):
    id: int
    name: str
    teacher_id: int | None = None
    student_count: int = 0

class TeacherCreate(BaseModel):
    fio: str = Field(min_length=2, max_length=100)
    classroom_id: int | None = Field(default=None, gt=0)

class TeacherUpdate(BaseModel):
    fio: str | None = Field(default=None, min_length=2, max_length=100)
    classroom_id: int | None = Field(default=None, gt=0)

class Teacher(BaseModel):
    id: int
    fio: str
    classroom_id: int | None = None

class StudentCreate(BaseModel):
    fio: str = Field(min_length=2, max_length=100)
    birth_date: date
    rating_position: int = Field(ge=1)
    classroom_id: int = Field(gt=0)

class StudentUpdate(BaseModel):
    fio: str | None = Field(default=None, min_length=2, max_length=100)
    birth_date: date | None = None
    rating_position: int | None = Field(default=None, ge=1)
    classroom_id: int | None = Field(default=None, gt=0)

class Student(BaseModel):
    id: int
    fio: str
    birth_date: date
    rating_position: int
    classroom_id: int