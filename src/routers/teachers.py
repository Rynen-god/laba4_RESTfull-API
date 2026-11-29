from fastapi import APIRouter, HTTPException

from .. import schemas, models, database

router = APIRouter(
    prefix="/api/teachers",
    tags=["Teachers"]
)

@router.get("")
def list_teachers():
    return {"list": list(database.teachers.values())}

@router.get("/{item_id}")
def get_teacher(item_id: int):
    teacher = database.teachers.get(item_id)

    if teacher is None:
        raise HTTPException(404, "Учитель не найден")

    return {"teacher": teacher}

@router.post("")
def create_teacher(data: schemas.TeacherCreate):
    values = data.model_dump()
    teacher_id = database.teacher_id_counter
    classroom_id = values["classroom_id"]

    if classroom_id is not None and classroom_id not in database.classrooms:
        raise HTTPException(400, "Класс не найден")

    teacher = models.create_teacher(
        teacher_id=teacher_id,
        fio=values["fio"],
        classroom_id=classroom_id
    )

    database.teachers[teacher_id] = teacher
    database.teacher_id_counter += 1

    return {"teacher": teacher}

@router.patch("/{item_id}")
def update_teacher(
    item_id: int,
    data: schemas.TeacherUpdate
):
    teacher = database.teachers.get(item_id)

    if teacher is None:
        raise HTTPException(404, "Учитель не найден")

    values = data.model_dump(exclude_unset=True)

    classroom_id = values.get(
        "classroom_id",
        teacher["classroom_id"]
    )

    if classroom_id is not None and classroom_id not in database.classrooms:
        raise HTTPException(400, "Класс не найден")

    teacher.update(values)

    return {"teacher": teacher}

@router.delete("/{item_id}", status_code=202)
def delete_teacher(item_id: int):
    teacher = database.teachers.get(item_id)

    if teacher is None:
        raise HTTPException(404, "Учитель не найден")

    del database.teachers[item_id]

    for classroom in database.classrooms.values():
        if classroom["teacher_id"] == item_id:
            classroom["teacher_id"] = None

    return {"message": "Учитель успешно удалён"}