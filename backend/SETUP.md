# Backend Setup Instructions

## Prerequisites
- Python 3.8 or higher installed
- pip package manager

## Step-by-Step Setup

### 1. Navigate to Backend Directory
```bash
cd backend
```

### 2. Create Virtual Environment
```bash
python -m venv venv
```

### 3. Activate Virtual Environment

**On Windows:**
```bash
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Create Database and Tables
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create Superuser (Optional - for Admin Panel)
```bash
python manage.py createsuperuser
```
Follow the prompts to create an admin account.

### 7. Run Development Server
```bash
python manage.py runserver
```

The server will start at `http://localhost:8000`

### 8. Access Admin Panel (Optional)
Navigate to `http://localhost:8000/admin` and login with your superuser credentials.

## API Testing

You can test the API using tools like:
- Postman
- cURL
- Django REST Framework's browsable API at `http://localhost:8000/api/`

## Common Commands

### Create new migrations after model changes:
```bash
python manage.py makemigrations
```

### Apply migrations:
```bash
python manage.py migrate
```

### Create superuser:
```bash
python manage.py createsuperuser
```

### Run tests:
```bash
python manage.py test
```

### Collect static files (for production):
```bash
python manage.py collectstatic
```

## Environment Variables (Optional)

Create a `.env` file in the backend directory:
```
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

## Troubleshooting

### Port already in use:
```bash
python manage.py runserver 8001
```

### Database issues:
Delete `db.sqlite3` and run migrations again:
```bash
rm db.sqlite3
python manage.py migrate
```

### Module not found:
Make sure virtual environment is activated and dependencies are installed:
```bash
pip install -r requirements.txt
```
