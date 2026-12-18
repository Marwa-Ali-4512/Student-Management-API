#  Student Management REST API

A RESTful API built with **Python, FastAPI, and SQLite** to manage student records efficiently. This project provides complete CRUD functionality, allowing users to create, retrieve, update, and delete student information through HTTP requests.

##  Features

- **Create Students:** Add new student records.
- **View Students:** Retrieve all registered students.
- **Get Student Details:** Find a student using their unique ID.
- **Update Students:** Modify existing student information.
- **Delete Students:** Remove student records from the database.
- **Data Validation:** Validate incoming data using Pydantic.
- **Database Integration:** Store student information using SQLite.
- **Interactive API Documentation:** Explore and test endpoints using Swagger UI.

##  Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API development |
| SQLite | Database management |
| SQL | Database queries |
| Pydantic | Data validation |
| Uvicorn | ASGI server |
| Postman | API testing |

##  Project Structure

```text
StudentManagementAPI/
│
├── main.py
├── database.py
├── models.py
├── schemas.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

The `students.db` database file is generated automatically when the application runs.

##  Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/Marwa-Ali-4512/StudentManagementAPI.git
```

### 2. Navigate to the Project

```bash
cd StudentManagementAPI
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
uvicorn main:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

##  API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/students` | Create a student |
| GET | `/students` | Retrieve all students |
| GET | `/students/{id}` | Retrieve a student by ID |
| PUT | `/students/{id}` | Update student details |
| DELETE | `/students/{id}` | Delete a student |

##  API Documentation

FastAPI automatically generates interactive API documentation.

After starting the server, visit:

`http://127.0.0.1:8000/docs`

Use Swagger UI to explore endpoints, send requests, and view responses.

##  Example Request

**POST — Add a Student**

```json
{
  "name": "Ali Ahmed",
  "age": 22,
  "course": "Artificial Intelligence",
  "email": "ali@example.com"
}
```

##  Project Objective

The objective of this project is to understand backend development, REST API architecture, database integration, CRUD operations, and API testing using Python technologies.


