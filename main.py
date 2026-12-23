
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Student(BaseModel):
    Student_id: int
    name: str
    department: str
    year: str
    email: str

students = [
    Student(
        Student_id=101,
        name="sharrr",
        department="IT",
        year="1st year",
        email="sgadh@gmail.com"
    ),
    Student(
        Student_id=102,
        name="hariiii",
        department="CSE",
        year="2nd year",
        email="3fdffsdfs@gmail.com"
    ),
    Student(
        Student_id=103,
        name="pathma",
        department="AIDS",
        year="2nd year",
        email="3fdbhfs@gmail.com"
    )
]

# GET - Get one student
@app.get("/students/{student_id}")
def get_student(student_id: int):
    for student in students:
        if student.Student_id == student_id:
            return student

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )

# PUT - Update student
@app.put("/students/{student_id}")
def update_student(student_id: int, updated_student: Student):

    for index, student in enumerate(students):
        if student.Student_id == student_id:

            if updated_student.Student_id != student_id:
                raise HTTPException(
                    status_code=400,
                    detail="Student ID cannot be changed"
                )

            students[index] = updated_student

            return {
                "message": "Student updated successfully",
                "student": updated_student
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )

@app.post("/students")
def add_student(student: Student):

    for s in students:
        if s.Student_id == student.Student_id:
            raise HTTPException(
                status_code=400,
                detail="Student ID already exists"
            )

    students.append(student)

    return {
        "message": "Student added successfully",
        "student": student
    }
@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    for student in students:
        if student.Student_id == student_id:
            students.remove(student)

            return {
                "message": "Student deleted successfully",
                "student_id": student_id
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )
@app.get("/students")
def get_all_students():
    return {
        "message": "All students retrieved successfully",
        "total_students": len(students),
        "students": students
    }