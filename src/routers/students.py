from fastapi import APIRouter, HTTPException

from .. import schemas, models, database

router = APIRouter(
    prefix="/api/students",
    tags=["Students"]
)

@router.get("")
def list_students():
    return {"list": list(database.students.values())}

@router.get("/{item_id}")
def get_student(item_id: int):
    student = database.students.get(item_id)

    if student is None:
        raise HTTPException(404, "Ученик не найден")

    return {"student": student}

@router.post("")
def create_student(data: schemas.StudentCreate):
    values = data.model_dump()
    student_id = database.student_id_counter
    classroom_id = values["classroom_id"]

    if classroom_id not in database.classrooms:
        raise HTTPException(400, "Класс не найден")

    if database.get_student_count(classroom_id) >= 40:
        raise HTTPException(
            400,
            "В классе не может быть больше 40 учеников"
        )

    student = models.create_student(
        student_id=student_id,
        fio=values["fio"],
        birth_date=values["birth_date"].isoformat(),
        rating_position=values["rating_position"],
        classroom_id=classroom_id
    )

    database.students[student_id] = student
    database.student_id_counter += 1

    return {"student": student}

@router.patch("/{item_id}")
def update_student(
    item_id: int,
    data: schemas.StudentUpdate
):
    student = database.students.get(item_id)

    if student is None:
        raise HTTPException(404, "Ученик не найден")

    values = data.model_dump(exclude_unset=True)

    classroom_id = values.get(
        "classroom_id",
        student["classroom_id"]
    )

    if classroom_id is None or classroom_id not in database.classrooms:
        raise HTTPException(400, "Класс не найден")

    if classroom_id != student["classroom_id"]:
        if database.get_student_count(classroom_id) >= 40:
            raise HTTPException(
                400,
                "В классе не может быть больше 40 учеников"
            )

    if values.get("birth_date") is not None:
        values["birth_date"] = values["birth_date"].isoformat()

    student.update(values)

    return {"student": student}

@router.delete("/{item_id}", status_code=202)
def delete_student(item_id: int):
    student = database.students.get(item_id)

    if student is None:
        raise HTTPException(404, "Ученик не найден")

    del database.students[item_id]

    return {"message": "Ученик успешно удалён"}