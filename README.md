# 📋 Todo Application

A beautiful, feature-rich Todo application built with Django REST Framework backend and ReactJS frontend. This application allows users to manage their tasks efficiently with features like categorization, priority levels, due dates, search, and filtering.

## ✨ Features

### User Features
- **User Authentication** - Secure signup, login, and logout functionality
- **Task Management** - Create, read, update, and delete tasks
- **Task Categorization** - Organize tasks with custom categories and colors
- **Priority Levels** - Set task priorities (Low, Medium, High)
- **Due Dates** - Set deadlines for your tasks
- **Task Completion** - Mark tasks as completed/incomplete
- **Search & Filter** - Search tasks and filter by status, priority, category
- **Statistics Dashboard** - View task statistics at a glance
- **Dark/Light Mode** - Toggle between themes for comfortable viewing
- **Responsive Design** - Works seamlessly on desktop, tablet, and mobile

### Technical Features
- JWT Authentication with automatic token refresh
- RESTful API architecture
- Beautiful, modern UI with smooth animations
- Fully responsive design
- Secure and scalable architecture

## 🛠️ Technology Stack

### Backend
- Python 3.x
- Django 4.2.7
- Django REST Framework 3.14.0
- Simple JWT for authentication
- SQLite database (easily configurable for PostgreSQL/MySQL)

### Frontend
- React 18.2.0
- React Router for navigation
- Axios for API calls
- React Toastify for notifications
- Date-fns for date formatting
- CSS3 with CSS variables for theming

## 📁 Project Structure

```
To-Do-App/
├── backend/
│   ├── todo_project/
│   │   ├── __init__.py
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── wsgi.py
│   │   └── asgi.py
│   ├── tasks/
│   │   ├── models.py
│   │   ├── views.py
│   │   ├── serializers.py
│   │   ├── urls.py
│   │   └── admin.py
│   ├── users/
│   │   ├── views.py
│   │   ├── serializers.py
│   │   └── urls.py
│   ├── manage.py
│   └── requirements.txt
└── frontend/
    ├── public/
    ├── src/
    │   ├── components/
    │   │   ├── Auth/
    │   │   ├── Dashboard/
    │   │   ├── Header/
    │   │   ├── Sidebar/
    │   │   ├── Tasks/
    │   │   └── Stats/
    │   ├── context/
    │   ├── utils/
    │   ├── App.js
    │   └── index.js
    └── package.json
```

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- Node.js 14 or higher
- npm or yarn

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
```

3. Activate the virtual environment:
- On Windows:
```bash
venv\Scripts\activate
```
- On macOS/Linux:
```bash
source venv/bin/activate
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

6. Create a superuser (optional, for admin access):
```bash
python manage.py createsuperuser
```

7. Start the development server:
```bash
python manage.py runserver
```

The backend will be running at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm start
```

The frontend will be running at `http://localhost:3000`

## 📝 Usage

1. **Register a New Account**
   - Navigate to `http://localhost:3000/register`
   - Fill in your details and create an account

2. **Login**
   - Use your credentials to log in at `http://localhost:3000/login`

3. **Create Tasks**
   - Click the "+ Add Task" button
   - Fill in task details including title, description, category, priority, and due date
   - Click "Create Task"

4. **Manage Categories**
   - Use the sidebar to create custom categories with colors
   - Filter tasks by category

5. **Filter and Search**
   - Use the search bar to find specific tasks
   - Filter by completion status, priority, or category using the sidebar

6. **Toggle Theme**
   - Click the theme toggle button (🌙/☀️) in the header to switch between dark and light modes

## 🔐 API Endpoints

### Authentication
- `POST /api/auth/register/` - Register a new user
- `POST /api/auth/login/` - Login user
- `POST /api/auth/logout/` - Logout user
- `POST /api/auth/token/refresh/` - Refresh access token
- `GET /api/auth/profile/` - Get user profile

### Tasks
- `GET /api/tasks/` - List all tasks (with filtering)
- `POST /api/tasks/` - Create a new task
- `GET /api/tasks/{id}/` - Get task details
- `PATCH /api/tasks/{id}/` - Update a task
- `DELETE /api/tasks/{id}/` - Delete a task
- `POST /api/tasks/{id}/toggle_complete/` - Toggle task completion
- `GET /api/tasks/stats/` - Get task statistics

### Categories
- `GET /api/tasks/categories/` - List all categories
- `POST /api/tasks/categories/` - Create a new category
- `PATCH /api/tasks/categories/{id}/` - Update a category
- `DELETE /api/tasks/categories/{id}/` - Delete a category

### Tags
- `GET /api/tasks/tags/` - List all tags
- `POST /api/tasks/tags/` - Create a new tag
- `PATCH /api/tasks/tags/{id}/` - Update a tag
- `DELETE /api/tasks/tags/{id}/` - Delete a tag

## 🎨 Customization

### Backend
- Modify `settings.py` to change database settings, add middleware, etc.
- Update `SECRET_KEY` in `settings.py` for production
- Configure email settings for password reset functionality

### Frontend
- Modify CSS variables in `index.css` to change colors and theme
- Update `api.js` to change the API base URL
- Customize components in the `src/components` directory

## 🔒 Security Considerations

For production deployment:
1. Set `DEBUG = False` in Django settings
2. Change `SECRET_KEY` to a secure random value
3. Update `ALLOWED_HOSTS` in settings.py
4. Configure proper CORS settings
5. Use environment variables for sensitive data
6. Use HTTPS for all communications
7. Implement rate limiting
8. Set up proper database (PostgreSQL recommended)

## 📦 Deployment

### Backend Deployment (Example with Heroku)
1. Install Heroku CLI
2. Create a `Procfile` with: `web: gunicorn todo_project.wsgi`
3. Add `gunicorn` to requirements.txt
4. Set environment variables
5. Deploy: `git push heroku main`

### Frontend Deployment (Example with Vercel/Netlify)
1. Build the production version: `npm run build`
2. Deploy the `build` folder
3. Set environment variable for API URL

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is open source and available under the MIT License.

## 👤 Author

Created with ❤️ by [Your Name]

## 🐛 Known Issues

None at the moment. Please report any issues you find!

## 📧 Support

For support, email your-email@example.com or open an issue on GitHub.

## 🙏 Acknowledgments

- Django REST Framework documentation
- React documentation
- The open-source community

---

**Happy Task Managing! 🎉**
