classrooms = {}
teachers = {}
students = {}

classroom_id_counter = 1
teacher_id_counter = 1
student_id_counter = 1

def get_student_count(classroom_id):
    return sum(
        1
        for student in students.values()
        if student["classroom_id"] == classroom_id
    )

def reset_data():
    global classroom_id_counter
    global teacher_id_counter
    global student_id_counter

    classrooms.clear()
    teachers.clear()
    students.clear()

    classroom_id_counter = 1
    teacher_id_counter = 1
    student_id_counter = 1