# FastAPI Complete Course 2026 🚀
A comprehensive FastAPI course from **Zero to Hero** covering APIs, Databases, Authentication, and Docker.

## 📚 Course Modules

| Module | File | Description |
|--------|------|-------------|
| 1 | `main.py` | FastAPI basics, routing, HTTP methods |
| 2 | `post.py` | Pydantic models, data validation |
| 3 | `CRUD.py`, `student.py` | Complete CRUD operations |
| 4 | `database.py`, `model.py`, `project.py` | SQLAlchemy ORM with MySQL |
| 5 | `auth/` | JWT Authentication & Role-Based Access |
| 6 | `Dockerfile`, `docker-compose.yml` | Docker containerization |

## 🚀 Quick Start

### With Docker (Recommended)
```bash
docker-compose up --build
# Access API at http://localhost:8000
# Access Docs at http://localhost:8000/docs
A comprehensive FastAPI course that takes you from **Zero to Hero** in building modern, production-ready APIs with Python. This course covers everything from basic routing to advanced authentication with JWT and containerization with Docker.

## 📚 Table of Contents

- [Overview](#overview)
- [Course Modules](#course-modules)
- [Project Structure](#project-structure)
- [Installation & Setup](#installation--setup)
- [Docker Containerization](#docker-containerization)
- [API Documentation](#api-documentation)
- [Features](#features)
- [Technologies Used](#technologies-used)

---

## Overview

**FastAPI** is a modern, high-performance web framework for building APIs with Python. It's designed to be:

- ⚡ **Fast**: One of the fastest Python frameworks, on par with Node.js and Go
- 🎯 **Easy**: Smaller learning curve than Django and Flask
- 🏭 **Production-Ready**: Used by Microsoft, Uber, Netflix, and more
- 🤖 **AI-Friendly**: Perfect for ML and MLOps applications

### Why FastAPI in 2026?

| Feature | Benefit |
|---------|---------|
| Automatic API Documentation | Interactive docs at `/docs` and `/redoc` |
| Type Hints with Pydantic | Data validation using Python type hints |
| Async Support | Build high-performance async APIs |
| Dependency Injection | Clean, testable code architecture |

---

## Course Modules

### 📘 Module 1: Foundations (`main.py`)
**Basic FastAPI concepts and routing**

- ✅ First FastAPI application
- ✅ Path parameters and query parameters
- ✅ HTTP methods (GET, POST, PUT, DELETE)
- ✅ Optional parameters with `typing.Optional`
- ✅ Interactive API documentation

```python
@app.get("/")
def read_root():
    return {"message": "Hello World"}

@app.get("/about/{name}")
def about_route(name: str, age: Optional[int] = None):
    return {"message": f"This is {name}'s about section, age: {age}"}
```

**Key Learning:** Access with query params: `/about/John?age=25`

---

### 📗 Module 2: Pydantic Models (`post.py`)
**Data validation and serialization**

- ✅ Pydantic `BaseModel` for request/response schemas
- ✅ Creating data models with type hints
- ✅ POST request handling
- ✅ Automatic data validation

```python
class Student(BaseModel):
    name: str
    age: int
    roll: int

@app.post("/create_students")
def create_students(student: Student):
    return {"name": student.name, "age": student.age}
```

---

### 📙 Module 3: CRUD Operations (`CRUD.py`, `student.py`)
**Complete Create, Read, Update, Delete functionality**

#### CRUD.py - Book Library API
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/books` | List all books |
| GET | `/books/{book_id}` | Get specific book |
| POST | `/books` | Add new book |
| PUT | `/books/{book_id}` | Update book |
| DELETE | `/books/{book_id}` | Delete book |

#### student.py - Classroom Management API
Similar CRUD pattern for student records with proper error handling using `HTTPException`.

**Key Features:**
- In-memory data storage (JSON list)
- HTTP status codes
- Error handling with `HTTPException`
- Pydantic models for data validation

---

### 📕 Module 4: Database Integration (`database.py`, `model.py`, `project.py`)
**SQLAlchemy ORM with MySQL**

#### File Structure
| File | Purpose |
|------|---------|
| `database.py` | Database connection & session management |
| `model.py` | SQLAlchemy ORM models |
| `project.py` | API endpoints with database operations |
| `create_table.py` | Database table creation script |

#### Database Models
```python
# model.py
class User(Base):
    __tablename__ = "Users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(255), unique=True, index=True)
    email = Column(String(255), unique=True, index=True)
    password = Column(String(255))
    role = Column(String(50), default="user")

class Book(Base):
    __tablename__ = "library"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255))
    price = Column(Integer, index=True)
    Publish_date = Column(String(255))
```

#### Key Concepts
- **SQLAlchemy ORM**: Object-Relational Mapping
- **Database Sessions**: `SessionLocal` with dependency injection
- **CRUD with Database**: Create, Read operations with SQLAlchemy
- **Docker MySQL**: Database runs in Docker container

---

### 🔐 Module 5: Authentication & Authorization (`auth/`)
**JWT-based authentication with role-based access control**

#### Architecture
```
auth/
├── __init__.py          # Package initialization
├── auth_database.py     # Database configuration
├── auth_model.py        # User SQLAlchemy model
├── auth_table.py        # Database initialization & schema sync
├── schemas.py           # Pydantic request/response models
├── utils.py             # Password hashing with Argon2
├── key.py               # Secret key generator (utility)
└── main.py              # Authentication API endpoints
```

#### Authentication Flow
```
1. User Registration (/signup)
   ↓
2. Login with credentials (/login)
   ↓
3. Receive JWT access token
   ↓
4. Use token in Authorization: Bearer <token> header
   ↓
5. Access protected routes based on role
```

#### API Endpoints
| Endpoint | Method | Auth Required | Description |
|----------|--------|---------------|-------------|
| `/signup` | POST | No | Register new user |
| `/login` | POST | No | Login, get JWT token |
| `/protected` | GET | Yes | Test protected route |
| `/profile` | GET | Yes | View profile (user/admin) |
| `/user/dashboard` | GET | Yes | User only access |
| `/admin/dashboard` | GET | Yes | Admin only access |

#### Security Features
- ✅ **OAuth2 with Password & Bearer Token**
- ✅ **JWT (JSON Web Tokens)** for stateless auth
- ✅ **Argon2 Password Hashing** - Never store plain passwords
- ✅ **Role-Based Access Control (RBAC)** - User vs Admin permissions
- ✅ **Environment Variables** for secrets (SECRET_KEY)

#### User Roles
| Role | Access |
|------|--------|
| `user` | `/profile`, `/user/dashboard`, `/protected` |
| `admin` | All user routes + `/admin/dashboard` |

---

### 🐳 Module 6: Docker Containerization
**Deploy anywhere with Docker**

#### Files
| File | Purpose |
|------|---------|
| `Dockerfile` | Image build instructions |
| `docker-compose.yml` | Multi-service orchestration |
| `.dockerignore` | Exclude files from build |
| `entrypoint.sh` | Container startup script |

#### Services Architecture
```yaml
services:
  mysql:           # Database container
    image: mysql:8.0
    ports: 3307:3306
    
  auth-service:    # FastAPI application
    build: .
    ports: 8000:8000
    depends_on: mysql
```

#### Docker Commands
```bash
# Build and start all services
docker-compose up --build

# Run in background
docker-compose up -d --build

# View logs
docker-compose logs -f auth-service

# Stop services
docker-compose down

# Stop and remove volumes
docker-compose down -v
```

#### Environment Variables
| Variable | Description |
|----------|-------------|
| `SECRET_KEY` | JWT signing key |
| `MYSQL_USER` | Database username |
| `MYSQL_PASS` | Database password |
| `MYSQL_HOST` | Database host (service name in Docker) |
| `MYSQL_DATABASE` | Database name |

---

## Project Structure

```
Fastapi_Course_2026/
│
├── 📄 main.py                      # Module 1: Foundations
├── 📄 post.py                      # Module 2: Pydantic Models  
├── 📄 CRUD.py                      # Module 3: Book Library CRUD
├── 📄 student.py                   # Module 3: Classroom CRUD
│
├── 📄 database.py                  # Module 4: DB connection
├── 📄 model.py                     # Module 4: ORM models
├── 📄 project.py                   # Module 4: DB API endpoints
├── 📄 create_table.py              # Module 4: Table creation
│
├── 📁 auth/                        # Module 5: Authentication
│   ├── __init__.py
│   ├── auth_database.py
│   ├── auth_model.py
│   ├── auth_table.py
│   ├── schemas.py
│   ├── utils.py
│   ├── key.py
│   └── main.py
│
├── 🐳 Dockerfile                   # Container definition
├── 🐳 docker-compose.yml           # Multi-container setup
├── 🐳 entrypoint.sh                # Startup script
├── 📋 requirements.txt             # Python dependencies
├── 🚫 .dockerignore                # Docker exclusions
├── 🚫 .gitignore                   # Git exclusions
└── 📖 Readme.md                    # This file
```

---

## Installation & Setup

### Prerequisites
- Python 3.11+
- MySQL (or Docker for containerized database)
- Docker & Docker Compose (optional)

### Option 1: Local Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Fastapi_Course_2026
   ```

2. **Create virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # Linux/Mac
   # or
   venv\Scripts\activate     # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Setup MySQL Database**
   - Create database `fastapi_db`
   - Update `database.py` with your credentials

5. **Run the application**
   ```bash
   # Module 1: Basics
   uvicorn main:app --reload
   
   # Module 4: Database API
   uvicorn project:app --reload
   
   # Module 5: Authentication
   uvicorn auth.main:app --reload
   ```

6. **Access the API**
   - Application: http://127.0.0.1:8000
   - Swagger UI Docs: http://127.0.0.1:8000/docs
   - ReDoc: http://127.0.0.1:8000/redoc

### Option 2: Docker Setup (Recommended)

```bash
# Start all services
docker-compose up --build

# Access the API at http://localhost:8000
# Access Swagger Docs at http://localhost:8000/docs
```

---

## API Documentation

### Interactive Documentation
FastAPI automatically generates interactive API documentation:

| URL | Description |
|-----|-------------|
| `/docs` | Swagger UI - Interactive API testing |
| `/redoc` | ReDoc - Alternative documentation style |
| `/openapi.json` | OpenAPI schema (JSON) |

### Testing the Auth API

#### 1. Register a User
```bash
curl -X POST "http://localhost:8000/signup" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john_doe",
    "email": "john@example.com",
    "password": "securepassword",
    "role": "user"
  }'
```

#### 2. Login
```bash
curl -X POST "http://localhost:8000/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=john_doe&password=securepassword"
```

**Response:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

#### 3. Access Protected Route
```bash
curl -X GET "http://localhost:8000/protected" \
  -H "Authorization: Bearer YOUR_JWT_TOKEN"
```

---

## Features

- ✅ **6 Progressive Learning Modules** - From basics to production
- ✅ **Complete CRUD Operations** - With in-memory and database storage
- ✅ **SQLAlchemy ORM Integration** - MySQL database support
- ✅ **JWT Authentication** - Secure, stateless authentication
- ✅ **Role-Based Authorization** - User and Admin permissions
- ✅ **Docker Containerization** - Deploy anywhere
- ✅ **Automatic API Documentation** - Swagger UI & ReDoc
- ✅ **Password Hashing** - Argon2 for secure password storage
- ✅ **Environment Configuration** - 12-factor app principles
- ✅ **Health Checks** - Docker compose with service dependencies

---

## Technologies Used

| Technology | Purpose |
|------------|---------|
| **FastAPI** | Modern, fast web framework |
| **Uvicorn** | ASGI server |
| **Pydantic** | Data validation using Python type hints |
| **SQLAlchemy** | SQL toolkit and ORM |
| **PyMySQL** | MySQL database driver |
| **Python-JOSE** | JWT token handling |
| **Passlib** | Password hashing |
| **Argon2** | Modern password hashing algorithm |
| **Docker** | Containerization |
| **Docker Compose** | Multi-container orchestration |
| **MySQL 8.0** | Relational database |

---

## Learning Path

```
Module 1: Foundations
    ↓
Module 2: Pydantic Models
    ↓
Module 3: CRUD Operations
    ↓
Module 4: Database Integration
    ↓
Module 5: Authentication & Authorization ⭐
    ↓
Module 6: Docker Containerization ⭐
```

**⭐ Star modules indicate production-ready implementations**

---

## Useful Commands

```bash
# Run FastAPI app
uvicorn main:app --reload
uvicorn auth.main:app --reload --port 8000

# Docker operations
docker-compose up --build
docker-compose down -v
docker ps
docker logs auth-app

# Database
docker exec -it mysql-db-fastapi mysql -u root -p
```

---

## License

MIT License - Feel free to use this course for your own learning or teaching!

---

## Acknowledgments

This course was created with passion for learning and sharing knowledge about modern Python API development. FastAPI's excellent documentation and community made this journey enjoyable.

**Happy Coding! 🚀**

---

<p align="center">
  <b>Built with ❤️ using FastAPI & Python</b>
</p>
---

## 🐳 Docker Hub Repository

### Pull and Run

This project is containerized and available on Docker Hub. You can pull and run it anywhere:

```bash
# Pull the image from Docker Hub
docker pull yourusername/fastapi-auth:latest

# Run with environment variables
docker run -d \
  -p 8000:8000 \
  -e SECRET_KEY="your-secret-key-here" \
  -e MYSQL_USER="root" \
  -e MYSQL_PASS="your-password" \
  -e MYSQL_HOST="your-mysql-host" \
  -e MYSQL_DATABASE="fastapi_db" \
  --name fastapi-auth \
  yourusername/fastapi-auth:latest
```

### Docker Compose (Production)

Create a `docker-compose.prod.yml`:

```yaml
version: '3.8'

services:
  mysql:
    image: mysql:8.0
    container_name: mysql-prod
    environment:
      MYSQL_ROOT_PASSWORD: ${MYSQL_ROOT_PASSWORD}
      MYSQL_DATABASE: fastapi_db
    volumes:
      - mysql_prod_data:/var/lib/mysql
    networks:
      - prod-network

  auth-service:
    image: yourusername/fastapi-auth:latest  # Pulled from Docker Hub
    container_name: fastapi-auth-prod
    environment:
      SECRET_KEY: ${SECRET_KEY}
      MYSQL_USER: ${MYSQL_USER}
      MYSQL_PASS: ${MYSQL_PASS}
      MYSQL_HOST: mysql
      MYSQL_DATABASE: fastapi_db
    ports:
      - "8000:8000"
    depends_on:
      - mysql
    networks:
      - prod-network

volumes:
  mysql_prod_data:

networks:
  prod-network:
```

Run with:
```bash
docker-compose -f docker-compose.prod.yml up -d
```

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `SECRET_KEY` | JWT signing key (generate strong key) | ✅ Yes |
| `MYSQL_USER` | Database username | ✅ Yes |
| `MYSQL_PASS` | Database password | ✅ Yes |
| `MYSQL_HOST` | MySQL host (service name in Docker) | ✅ Yes |
| `MYSQL_PORT` | MySQL port (default: 3306) | ❌ No |
| `MYSQL_DATABASE` | Database name | ✅ Yes |

### Build and Push Your Own

```bash
# Login to Docker Hub
docker login

# Build image
docker build -t yourusername/fastapi-auth:latest .

# Tag with version
docker tag yourusername/fastapi-auth:latest yourusername/fastapi-auth:v1.0.0

# Push to Docker Hub
docker push yourusername/fastapi-auth:latest
docker push yourusername/fastapi-auth:v1.0.0
```

---

## 📋 Project Ideas & Next Steps

Ready to build more? Check out **[project.md](./project.md)** for **10 production-ready project ideas** including:

- 📋 Task Management System
- 🛒 E-Commerce Platform  
- ✍️ Blog CMS
- 📚 Learning Management System
- 🏥 Telemedicine Platform
- 🏠 Real Estate Listing
- 🍔 Food Delivery App
- 🏨 Hotel Booking System
- 💳 SaaS Subscription Platform

Each project includes:
- ✅ Detailed feature list
- ✅ Database schema examples
- ✅ Difficulty rating
- ✅ Recommended tech stack

**Recommended Starter:** Task Management API - Uses your existing auth system with clear CRUD operations.

---

## 🌟 Support This Project

If you found this course helpful:

- ⭐ Star the repository
- 🐳 Pull the Docker image
- 🍴 Fork and build your own projects
- 📢 Share with fellow developers

---

**Built with ❤️ using FastAPI & Python** 🐍
