# 🛠️ Development Commands Cheat Sheet

## 🐍 Backend (Django) Commands

### Project Setup
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment (Windows)
venv\Scripts\activate

# Activate virtual environment (Mac/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Deactivate virtual environment
deactivate
```

### Database Commands
```bash
# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create specific app migration
python manage.py makemigrations tasks

# Show migrations
python manage.py showmigrations

# Rollback migrations
python manage.py migrate tasks 0001_initial

# Reset database (delete db.sqlite3 and remake)
rm db.sqlite3
python manage.py migrate
```

### Development Server
```bash
# Run development server
python manage.py runserver

# Run on specific port
python manage.py runserver 8001

# Run on all interfaces
python manage.py runserver 0.0.0.0:8000
```

### User Management
```bash
# Create superuser
python manage.py createsuperuser

# Change user password
python manage.py changepassword username
```

### Shell & Testing
```bash
# Django shell
python manage.py shell

# Run tests
python manage.py test

# Run specific app tests
python manage.py test tasks

# Run with coverage
coverage run --source='.' manage.py test
coverage report
```

### Static Files & Data
```bash
# Collect static files
python manage.py collectstatic

# Load data from fixture
python manage.py loaddata fixtures/data.json

# Dump data to fixture
python manage.py dumpdata tasks > fixtures/tasks.json
```

### Utilities
```bash
# Check for project issues
python manage.py check

# Show project configuration
python manage.py diffsettings

# Clear expired sessions
python manage.py clearsessions

# Create app
python manage.py startapp newapp
```

### Package Management
```bash
# Install new package
pip install package-name

# Update requirements.txt
pip freeze > requirements.txt

# Install from requirements
pip install -r requirements.txt

# Upgrade package
pip install --upgrade package-name

# Show installed packages
pip list
```

---

## ⚛️ Frontend (React) Commands

### Project Setup
```bash
# Install dependencies
npm install

# Install specific package
npm install package-name

# Install dev dependency
npm install --save-dev package-name

# Update packages
npm update

# Check outdated packages
npm outdated
```

### Development
```bash
# Start development server
npm start

# Start on different port
PORT=3001 npm start

# Build for production
npm run build

# Test the app
npm test

# Run tests with coverage
npm test -- --coverage

# Eject from Create React App (irreversible!)
npm run eject
```

### Code Quality
```bash
# Run ESLint
npm run lint

# Fix ESLint errors
npm run lint:fix

# Format with Prettier
npm run format

# Type check (if using TypeScript)
npm run type-check
```

### Package Management
```bash
# Remove package
npm uninstall package-name

# Remove unused packages
npm prune

# Clean install
rm -rf node_modules package-lock.json
npm install

# Check for security issues
npm audit

# Fix security issues
npm audit fix
```

### Production Build
```bash
# Create production build
npm run build

# Analyze bundle size
npm run build -- --stats
npm install -g webpack-bundle-analyzer
webpack-bundle-analyzer build/bundle-stats.json

# Serve production build locally
npx serve -s build
```

---

## 🔧 Git Commands

### Basic Operations
```bash
# Initialize repository
git init

# Add files
git add .
git add filename

# Commit changes
git commit -m "commit message"

# Push to remote
git push origin main

# Pull from remote
git pull origin main

# Check status
git status

# View commit history
git log
git log --oneline
```

### Branching
```bash
# Create new branch
git checkout -b feature-name

# Switch branch
git checkout branch-name

# List branches
git branch

# Delete branch
git branch -d branch-name

# Merge branch
git merge branch-name
```

### Remote Operations
```bash
# Add remote
git remote add origin url

# View remotes
git remote -v

# Change remote URL
git remote set-url origin new-url

# Clone repository
git clone repository-url
```

### Undoing Changes
```bash
# Discard changes in file
git checkout -- filename

# Unstage file
git reset HEAD filename

# Undo last commit (keep changes)
git reset --soft HEAD~1

# Undo last commit (discard changes)
git reset --hard HEAD~1

# Revert commit
git revert commit-hash
```

---

## 🐳 Docker Commands (Optional)

### Backend Docker
```bash
# Build image
docker build -t todo-backend .

# Run container
docker run -p 8000:8000 todo-backend

# Run with volume
docker run -v $(pwd):/app -p 8000:8000 todo-backend

# Stop container
docker stop container-id

# Remove container
docker rm container-id

# View logs
docker logs container-id
```

### Frontend Docker
```bash
# Build image
docker build -t todo-frontend .

# Run container
docker run -p 3000:3000 todo-frontend
```

### Docker Compose
```bash
# Start all services
docker-compose up

# Start in background
docker-compose up -d

# Stop services
docker-compose down

# Rebuild services
docker-compose up --build

# View logs
docker-compose logs

# Execute command in service
docker-compose exec backend python manage.py migrate
```

---

## 🗃️ Database Commands

### SQLite (Development)
```bash
# Open SQLite database
sqlite3 db.sqlite3

# Show tables
.tables

# Show schema
.schema table_name

# Execute query
SELECT * FROM tasks_task;

# Exit
.exit
```

### PostgreSQL (Production)
```bash
# Connect to database
psql -U username -d database_name

# List databases
\l

# List tables
\dt

# Describe table
\d table_name

# Execute query
SELECT * FROM tasks_task;

# Exit
\q
```

---

## 📦 Useful Development Tools

### API Testing
```bash
# Using curl
curl -X GET http://localhost:8000/api/tasks/ \
  -H "Authorization: Bearer YOUR_TOKEN"

# Using httpie (install: pip install httpie)
http GET localhost:8000/api/tasks/ \
  Authorization:"Bearer YOUR_TOKEN"
```

### File Watching
```bash
# Watch for file changes (Mac/Linux)
watch -n 1 "python manage.py check"

# Watch Python files
watchmedo shell-command \
  --patterns="*.py" \
  --recursive \
  --command='python manage.py check'
```

### Port Management
```bash
# Check what's using a port (Mac/Linux)
lsof -i :8000

# Check what's using a port (Windows)
netstat -ano | findstr :8000

# Kill process on port (Mac/Linux)
kill -9 $(lsof -t -i:8000)

# Kill process on port (Windows)
taskkill /PID process_id /F
```

---

## 🔍 Debugging Commands

### Backend Debugging
```bash
# Run with verbose output
python manage.py runserver --verbosity 2

# Use Django shell for debugging
python manage.py shell
>>> from tasks.models import Task
>>> Task.objects.all()

# Use pdb debugger
import pdb; pdb.set_trace()
```

### Frontend Debugging
```bash
# Run with verbose output
VERBOSE=true npm start

# Check bundle size
npm run build
ls -lh build/static/js/*.js

# Analyze why module is included
npm ls package-name
```

---

## 🚀 Deployment Commands

### Backend Deployment
```bash
# Install gunicorn
pip install gunicorn

# Run with gunicorn
gunicorn todo_project.wsgi:application

# Collect static files
python manage.py collectstatic --no-input

# Set environment variables
export DEBUG=False
export SECRET_KEY=your-secret-key
```

### Frontend Deployment
```bash
# Build for production
npm run build

# Deploy to Vercel
vercel

# Deploy to Netlify
netlify deploy --prod
```

---

## 🧪 Testing Commands

### Backend Testing
```bash
# Run all tests
python manage.py test

# Run specific test file
python manage.py test tasks.tests.test_models

# Run specific test class
python manage.py test tasks.tests.test_models.TaskModelTest

# Run specific test method
python manage.py test tasks.tests.test_models.TaskModelTest.test_task_creation

# Run with coverage
coverage run --source='.' manage.py test
coverage html
open htmlcov/index.html
```

### Frontend Testing
```bash
# Run tests
npm test

# Run tests with coverage
npm test -- --coverage

# Run tests in watch mode
npm test -- --watch

# Run specific test file
npm test -- TaskItem.test.js

# Update snapshots
npm test -- -u
```

---

## 📝 Quick Reference

### Most Used Backend Commands
```bash
python manage.py migrate           # Apply database changes
python manage.py makemigrations    # Create migrations
python manage.py runserver         # Start server
python manage.py createsuperuser   # Create admin user
python manage.py shell             # Interactive shell
```

### Most Used Frontend Commands
```bash
npm start                          # Start dev server
npm run build                      # Build for production
npm install                        # Install dependencies
npm test                           # Run tests
```

### Most Used Git Commands
```bash
git status                         # Check status
git add .                          # Stage all changes
git commit -m "message"            # Commit changes
git push                           # Push to remote
git pull                           # Pull from remote
```

---

**Pro Tip:** Create aliases for frequently used commands!

```bash
# Add to ~/.bashrc or ~/.zshrc

# Backend aliases
alias pm="python manage.py"
alias pms="python manage.py runserver"
alias pmm="python manage.py makemigrations && python manage.py migrate"

# Frontend aliases
alias ns="npm start"
alias nb="npm run build"
alias ni="npm install"

# Git aliases
alias gs="git status"
alias ga="git add"
alias gc="git commit -m"
alias gp="git push"
```
