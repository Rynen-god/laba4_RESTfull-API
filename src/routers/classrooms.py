from fastapi import APIRouter, HTTPException

from .. import schemas, models, database

router = APIRouter(
    prefix="/api/classrooms",
    tags=["Classrooms"]
)

@router.get("")
def list_classrooms():
    result = []

    for classroom in database.classrooms.values():
        item = classroom.copy()
        item["student_count"] = database.get_student_count(
            classroom["id"]
        )
        result.append(item)

    return {"list": result}

@router.get("/{item_id}")
def get_classroom(item_id: int):
    classroom = database.classrooms.get(item_id)

    if classroom is None:
        raise HTTPException(404, "Класс не найден")

    result = classroom.copy()
    result["student_count"] = database.get_student_count(item_id)

    return {"classroom": result}

@router.post("")
def create_classroom(data: schemas.ClassroomCreate):
    values = data.model_dump()
    classroom_id = database.classroom_id_counter

    teacher_id = values["teacher_id"]

    if teacher_id is not None and teacher_id not in database.teachers:
        raise HTTPException(400, "Учитель не найден")

    classroom = models.create_classroom(
        classroom_id=classroom_id,
        name=values["name"],
        teacher_id=teacher_id
    )

    database.classrooms[classroom_id] = classroom
    database.classroom_id_counter += 1

    result = classroom.copy()
    result["student_count"] = 0

    return {"classroom": result}

@router.patch("/{item_id}")
def update_classroom(
    item_id: int,
    data: schemas.ClassroomUpdate
):
    classroom = database.classrooms.get(item_id)

    if classroom is None:
        raise HTTPException(404, "Класс не найден")

    values = data.model_dump(exclude_unset=True)

    teacher_id = values.get(
        "teacher_id",
        classroom["teacher_id"]
    )

    if teacher_id is not None and teacher_id not in database.teachers:
        raise HTTPException(400, "Учитель не найден")

    classroom.update(values)

    result = classroom.copy()
    result["student_count"] = database.get_student_count(item_id)

    return {"classroom": result}

@router.delete("/{item_id}", status_code=202)
def delete_classroom(item_id: int):
    classroom = database.classrooms.get(item_id)

    if classroom is None:
        raise HTTPException(404, "Класс не найден")

    for student_id, student in list(database.students.items()):
        if student["classroom_id"] == item_id:
            del database.students[student_id]

    for teacher in database.teachers.values():
        if teacher["classroom_id"] == item_id:
            teacher["classroom_id"] = None

    del database.classrooms[item_id]

    return {"message": "Класс успешно удалён"}