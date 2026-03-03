# 🚀 Quick Start Guide

Get your Todo App up and running in minutes!

## Prerequisites Check
- [ ] Python 3.8+ installed (`python --version`)
- [ ] Node.js 14+ installed (`node --version`)
- [ ] npm installed (`npm --version`)

## 5-Minute Setup

### Step 1: Start Backend (Terminal 1)

```bash
# Navigate to backend
cd backend

# Create and activate virtual environment
python -m venv venv

# On Windows:
venv\Scripts\activate
# On Mac/Linux:
# source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Setup database
python manage.py migrate

# Start server
python manage.py runserver
```

✅ Backend should be running at http://localhost:8000

### Step 2: Start Frontend (Terminal 2)

```bash
# Navigate to frontend (from project root)
cd frontend

# Install dependencies
npm install

# Start development server
npm start
```

✅ Frontend should automatically open at http://localhost:3000

## First Time Use

1. **Register an Account**
   - Go to http://localhost:3000/register
   - Create your account

2. **Login**
   - Use your credentials to login

3. **Start Managing Tasks!**
   - Click "+ Add Task" to create your first task
   - Set priority, category, and due date
   - Mark tasks as complete when done

## Key Features to Try

- ✅ Create categories with custom colors
- ✅ Set task priorities (Low, Medium, High)
- ✅ Add due dates to tasks
- ✅ Search and filter tasks
- ✅ Toggle dark/light mode
- ✅ View task statistics

## Common Issues & Solutions

### Backend Issues

**Port 8000 already in use:**
```bash
python manage.py runserver 8001
```
Then update frontend API URL in `frontend/src/utils/api.js`

**Database errors:**
```bash
python manage.py migrate --run-syncdb
```

### Frontend Issues

**Port 3000 already in use:**
```bash
PORT=3001 npm start
```

**Module errors:**
```bash
rm -rf node_modules package-lock.json
npm install
```

**CORS errors:**
Make sure backend is running on http://localhost:8000

## Testing the Application

### Test Backend API
Visit: http://localhost:8000/api/tasks/
(You'll need to login first)

### Test Admin Panel
```bash
python manage.py createsuperuser
```
Then visit: http://localhost:8000/admin

## Project Structure Overview

```
To-Do-App/
├── backend/          # Django REST API
│   ├── tasks/       # Task management app
│   ├── users/       # User authentication
│   └── manage.py    # Django management
│
├── frontend/        # React application
│   ├── src/
│   │   ├── components/  # React components
│   │   ├── context/     # State management
│   │   └── utils/       # API utilities
│   └── package.json
│
└── README.md        # Full documentation
```

## Next Steps

- 📖 Read the full [README.md](README.md) for detailed documentation
- 🔧 Check [backend/SETUP.md](backend/SETUP.md) for backend configuration
- ⚛️ Check [frontend/SETUP.md](frontend/SETUP.md) for frontend configuration
- 🚀 Deploy your app to production

## Need Help?

- Check the troubleshooting sections in setup guides
- Review Django and React documentation
- Open an issue on GitHub

---

**Enjoy organizing your tasks! 🎉**
