# 📝 Task Manager API

## Overview

A simple Task Manager App built with Django REST Framework and JWT Authentication.
It allows users to sign up, log in, and manage their tasks (add, edit, delete, mark as completed).

## 🚀 Features

- User sign-up & login with JWT authentication (SimpleJWT)

- Create, view, update, and delete tasks

- Toggle task status (pending ↔ completed)

- User-specific tasks (each user only sees their own tasks)

- Secured API endpoints with Bearer Token

## ⚙️ Tech Stack

- Backend: Django, Django REST Framework

- Authentication: SimpleJWT (JSON Web Token)

- Database: SQLite (default, can be replaced with PostgreSQL/MySQL)

- API Testing: Postman

## 🔑 API Endpoints

### 🔹 Authentication

- Register → POST /api/register/

{
  "username": "testuser",
  "password": "mypassword"
}

- Login (get tokens) → POST /api/login/

{
  "username": "testuser",
  "password": "mypassword"
}

- Response: after login
{
  "refresh": "xxxxx",
  "access": "yyyyy"
}

- Refresh Token → POST /api/token/refresh/ if tocken is not working 

{
  "refresh": "xxxxx"
}

### 🔹 Tasks (Authenticated)

- Headers for all requests:

Authorization: Bearer <access_token>

- List tasks → GET /api/tasks/

- Create task → POST /api/tasks/

{
  "title": "Go to Delhi",
  "description": "For Business Meeting"
  "completed": false (This is default value)
}

- Update task (full) → PUT /api/tasks/<id>/

{
  "title": "Go to Delhi",
  "description": "For Business Meeting"
  "completed": true
}


- Update task (partial) → PATCH /api/tasks/<id>/

{
  "completed": true
}

- Delete task → DELETE /api/tasks/<id>/

## 🧪 Testing with Postman

- Register a user.

- Login to get access + refresh tokens.

- Use access token in Authorization tab → Type: Bearer Token.

- Test task CRUD endpoints.

## Usage
Once the application is running, you can interact with the API using tools like Postman or curl. The following endpoints are available:

- `POST /tasks` - Create a new task
- `GET /tasks` - Retrieve all tasks
- `GET /tasks/:id` - Retrieve a task by ID
- `PUT /tasks/:id` - Update a task by ID
- `DELETE /tasks/:id` - Delete a task by ID
