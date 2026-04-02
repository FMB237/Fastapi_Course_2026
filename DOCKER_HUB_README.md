🚀 FastAPI Auth Service - Production-Ready Authentication API

A complete, Dockerized authentication and authorization microservice built with FastAPI, featuring JWT tokens, role-based access control (RBAC), and secure password hashing.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✨ FEATURES

🔐 Authentication & Security
• JWT-based authentication with access tokens
• OAuth2 with Password & Bearer Token flow
• Argon2 password hashing (never store plain passwords!)
• Protected routes with role-based access control
• Environment-based secret key configuration

👥 Role-Based Access Control (RBAC)
• User registration with role assignment
• Login with username/password
• Protected endpoints for authenticated users
• Admin-only restricted areas
• Token-based authorization headers

🐳 Docker & Production Ready
• Multi-stage Docker build for minimal image size
• Docker Compose for easy local development
• MySQL 8.0 database integration
• Health checks and startup dependencies
• Environment variable configuration

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🚀 QUICK START

Pull and run in seconds:

    docker pull fmb237/fastapi-auth:latest
    
    docker run -d \\
      -p 8000:8000 \\
      -e SECRET_KEY="your-super-secret-key" \\
      -e MYSQL_USER="root" \\
      -e MYSQL_PASS="password" \\
      -e MYSQL_HOST="mysql" \\
      -e MYSQL_DATABASE="fastapi_db" \\
      --name fastapi-auth \\
      fmb237/fastapi-auth:latest

Or use Docker Compose:

    version: '3.8'
    services:
      mysql:
        image: mysql:8.0
        environment:
          MYSQL_ROOT_PASSWORD: rootpass
          MYSQL_DATABASE: fastapi_db
        
      auth-service:
        image: fmb237/fastapi-auth:latest
        ports:
          - "8000:8000"
        environment:
          SECRET_KEY: "your-secret-key"
          MYSQL_USER: root
          MYSQL_PASS: rootpass
          MYSQL_HOST: mysql
          MYSQL_DATABASE: fastapi_db
        depends_on:
          - mysql

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📡 API ENDPOINTS

Public Endpoints (No Auth Required):
┌─────────────┬────────┬──────────────────────────┐
│ Endpoint    │ Method │ Description              │
├─────────────┼────────┼──────────────────────────┤
│ /signup     │ POST   │ Register new user        │
│ /login      │ POST   │ Login, receive JWT token │
└─────────────┴────────┴──────────────────────────┘

Protected Endpoints (Auth Required):
┌──────────────────────┬────────┬──────────────────────────────┐
│ Endpoint             │ Method │ Access Level                 │
├──────────────────────┼────────┼──────────────────────────────┤
│ /protected           │ GET    │ Authenticated users          │
│ /profile             │ GET    │ Users & Admins               │
│ /user/dashboard      │ GET    │ Users only                   │
│ /admin/dashboard     │ GET    │ Admins only                  │
└──────────────────────┴────────┴──────────────────────────────┘

Interactive API Documentation:
• Swagger UI: http://localhost:8000/docs
• ReDoc: http://localhost:8000/redoc
• OpenAPI Schema: http://localhost:8000/openapi.json

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔧 ENVIRONMENT VARIABLES

Required:
┌──────────────┬─────────────────────────────────────┐
│ Variable     │ Description                         │
├──────────────┼─────────────────────────────────────┤
│ SECRET_KEY   │ JWT signing key (generate strong)   │
│ MYSQL_USER   │ Database username                   │
│ MYSQL_PASS   │ Database password                   │
│ MYSQL_HOST   │ MySQL host (service name/IP)        │
│ MYSQL_PORT   │ MySQL port (default: 3306)          │
│ MYSQL_DB     │ Database name                       │
└──────────────┴─────────────────────────────────────┘

Generate a secure SECRET_KEY:
    python -c "import secrets; print(secrets.token_urlsafe(32))"

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

💻 USAGE EXAMPLES

Register a New User:

    curl -X POST "http://localhost:8000/signup" \\
      -H "Content-Type: application/json" \\
      -d '{
        "username": "john_doe",
        "email": "john@example.com", 
        "password": "securepassword",
        "role": "user"
      }'

Login (Get JWT Token):

    curl -X POST "http://localhost:8000/login" \\
      -H "Content-Type: application/x-www-form-urlencoded" \\
      -d "username=john_doe&password=securepassword"

Response:
    {"access_token": "eyJhbGciOiJIUzI1NiIs...", "token_type": "bearer"}

Access Protected Route:

    curl -X GET "http://localhost:8000/protected" \\
      -H "Authorization: Bearer YOUR_JWT_TOKEN_HERE"

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🛠️ TECH STACK

Backend:
• FastAPI 0.115 - Modern, fast Python web framework
• Uvicorn - Lightning-fast ASGI server
• Python-JOSE - JWT token handling
• Passlib + Argon2 - Secure password hashing
• Pydantic - Data validation with Python type hints

Database:
• SQLAlchemy 2.0 - Modern SQL toolkit and ORM
• PyMySQL - MySQL database driver
• MySQL 8.0 - Production-grade database

DevOps:
• Docker - Containerization
• Docker Compose - Multi-container orchestration

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📊 PERFECT FOR

✓ Microservices authentication layer
✓ Starting new projects with built-in auth
✓ Learning JWT and RBAC implementation
✓ API development boilerplate
✓ Docker + FastAPI production examples

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🏷️ IMAGE TAGS

• latest - Most recent stable release
• v1.0.0 - Versioned releases
• slim - Minimal Alpine-based image (if available)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📚 DOCUMENTATION & RESOURCES

• GitHub Repository: https://github.com/FMB237/fastapi-course
• Full Course: 6 modules from basics to Docker deployment
• Project Ideas: Check PROJECTS.md for 10+ build ideas
• Issues & Support: GitHub Issues

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔐 SECURITY NOTES

• Always use strong, unique SECRET_KEY in production
• Run behind HTTPS in production (use reverse proxy)
• Never commit .env files with credentials
• MySQL should use strong root password
• Consider using Docker secrets for sensitive data

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📄 LICENSE

MIT License - Feel free to use in personal and commercial projects.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

💬 FEEDBACK

Found this helpful? Star ⭐ the GitHub repository!

Built with ❤️ using FastAPI & Python

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

SUPPORTED PLATFORMS: linux/amd64, linux/arm64
REPOSITORY: yourusername/fastapi-auth
VERSION: 1.0.0
LAST UPDATED: 2026