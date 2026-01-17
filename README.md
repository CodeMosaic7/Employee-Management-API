# Employee Management REST API

## 📌 Overview

This project is a **RESTful Employee Management API** built using **FastAPI**.
It provides secure CRUD operations to manage employees in a company, following REST principles, proper HTTP status codes, validation, authentication, and unit testing.

The API supports:

* Employee creation, retrieval, update, and deletion
* JWT-based authentication
* Filtering and pagination
* Automated API documentation (Swagger)
* Unit tests using Pytest

---

## 🛠️ Tech Stack

* **Python 3.12**
* **FastAPI**
* **SQLAlchemy**
* **SQLite**
* **JWT Authentication (OAuth2)**
* **Pytest**
* **Uvicorn**

---

## 📁 Project Structure

```
employee-api/
├── app/
│   ├── main.py
│   ├── auth.py
│   ├── crud.py
│   ├── database.py
│   ├── models/
│   │   └── employee_model.py
│   ├── schemas/
│   │   └── employee_schemas.py
│   └── routes/
│       ├── auth_route.py
│       └── employee_route.py
├── tests/
│   └── employees_test.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository

```bash
git clone <repository-url>
cd employee-api
```

### 2️⃣ Create Virtual Environment

```bash
python -m venv myenv
source myenv/bin/activate   # Linux / Mac
myenv\Scripts\activate      # Windows
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```bash
uvicorn app.main:app --reload
```

API will be available at:

```
http://localhost:8000
```

---

## 📘 API Documentation (Swagger)

FastAPI provides interactive API documentation automatically.

* Swagger UI:
  **[http://localhost:8000/docs](http://localhost:8000/docs)**

* ReDoc:
  **[http://localhost:8000/redoc](http://localhost:8000/redoc)**

---

## 🔐 Authentication

This API uses **JWT token-based authentication**.

### Get Access Token

**POST** `/api/token`

**Request (form-data):**

```
username: admin
password: admin123
```

**Response:**

```json
{
  "access_token": "<JWT_TOKEN>",
  "token_type": "bearer"
}
```

### Use Token

Add the token to request headers:

```
Authorization: Bearer <JWT_TOKEN>
```

All employee endpoints require authentication.

---

## 👨‍💼 Employee API Endpoints

### Create Employee

**POST** `/api/employees/`
**Status:** `201 Created`

### List Employees (Pagination & Filtering)

**GET** `/api/employees/`

Query Parameters:

* `page` (default: 1)
* `department` (optional)
* `role` (optional)

Example:

```
/api/employees/?page=2&department=HR
```

### Retrieve Single Employee

**GET** `/api/employees/{id}/`

* `200 OK`
* `404 Not Found` if ID does not exist

### Update Employee

**PUT** `/api/employees/{id}/`

* `200 OK`
* `404 Not Found`

### Delete Employee

**DELETE** `/api/employees/{id}/`

* `204 No Content`
* `404 Not Found`

---

## ✅ Validation & Error Handling

* Email must be valid and unique
* Name cannot be empty
* Proper HTTP status codes are returned:

  * `201 Created`
  * `400 Bad Request`
  * `404 Not Found`
  * `401 Unauthorized`
  * `204 No Content`

---

## 🧪 Running Tests

Run unit tests using Pytest:

```bash
pytest
```

Tests cover:

* Authentication
* CRUD operations
* Duplicate email validation
* Invalid employee IDs

---

## 🧾 Summary

This project demonstrates:

* RESTful API design
* Secure JWT authentication
* Clean and modular code organization
* Proper validation and error handling
* Automated testing
* Clear documentation

It was built as part of a backend developer hiring assignment.

---
