This is a simple Student Management REST API developed using Python and FastAPI.
It helps to manage student details through API operations.
- Python
- FastAPI
- Uvicorn
- Pydantic
- GET - View all students
- GET - View a student by ID
- POST - Add a new student
- PUT - Update student details
- DELETE - Delete a student
1. Install required packages:
 pip install fastapi uvicorn
2. Run the application:
python -m uvicorn main:app --reload
3. Open Swagger UI:
 http://127.0.0.1:8000/docs
Python REST API Mini Project
