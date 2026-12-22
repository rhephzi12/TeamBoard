# TeamBoard API

TeamBoard is a B2B Knowledge Base API built using
Django REST Framework and PostgreSQL.

## Features

- Company registration
- Automatic API key generation
- JWT authentication
- Knowledge Base searching
- Query usage tracking
- Admin usage dashboard

## Technologies

- Python
- Django
- Django REST Framework
- PostgreSQL
- Docker
- SimpleJWT

## Setup

### 1. Clone the repository

git clone <repository-url>

cd TeamBoard

### 2. Create virtual environment

python -m venv venv

### 3. Activate virtual environment

Windows:

venv\Scripts\activate

Linux/macOS:

source venv/bin/activate

### 4. Install dependencies

pip install -r requirements.txt

### 5. Configure environment variables

Create a .env file containing:

SECRET_KEY=<your-secret-key>
DEBUG=True
DB_NAME=teamboard_db
DB_USER=teamboard_user
DB_PASSWORD=<your-password>
DB_HOST=localhost
DB_PORT=5432

### 6. Start PostgreSQL

docker compose up -d

### 7. Run migrations

python manage.py makemigrations

python manage.py migrate

### 8. Seed Knowledge Base

python manage.py seed_kb

### 9. Start server

python manage.py runserver

## API Endpoints

POST /api/auth/register/

POST /api/auth/login/

POST /api/kb/query/

GET /api/admin/usage-summary/

## Authentication

Protected endpoints require a JWT access token.

Authorization: Bearer <access-token>

## Admin Access

The usage dashboard is accessible only to companies
whose role is set to admin.

## Postman

Import TeamBoard_Postman_Collection.json into Postman
to test the API.