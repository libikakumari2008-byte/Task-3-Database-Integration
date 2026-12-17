
# Employee Management API with SQLite

## Project Description
This project integrates SQLite database with FastAPI
to manage employee details and task status.

## Technologies Used
- Python
- FastAPI
- SQLite
- Uvicorn
- Pydantic

## Database Operations
- Create Employee Table
- Add Employee
- View Employee Details
- Update Employee Status
- Count Total Employees

## API Endpoints

1. GET / - Check API status
2. POST /employees - Add employee
3. GET /employees - View employees
4. PUT /employees/{employee_id} - Update status
5. GET /employees/count - Count employees

## Database
SQLite database is used to store employee records.

## Testing Results
- POST Employee – Successful
- GET Employees – Successful
- PUT Update Status – Successful
- GET Employee Count – Successful

## How to Run

Install packages:

pip install fastapi uvicorn

Run application:

uvicorn main:app --reload

Open documentation:

http://127.0.0.1:8000/docs

## Project Status
Completed
