def create_classroom(classroom_id, name, teacher_id=None):
    return {
        "id": classroom_id,
        "name": name,
        "teacher_id": teacher_id
    }

def create_teacher(teacher_id, fio, classroom_id=None):
    return {
        "id": teacher_id,
        "fio": fio,
        "classroom_id": classroom_id
    }

def create_student(
    student_id,
    fio,
    birth_date,
    rating_position,
    classroom_id
):
    return {
        "id": student_id,
        "fio": fio,
        "birth_date": birth_date,
        "rating_position": rating_position,
        "classroom_id": classroom_id
    }