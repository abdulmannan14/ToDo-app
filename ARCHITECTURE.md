# 🎨 Project Overview & Architecture

## 📊 Project Structure

```
To-Do-App/
│
├── 📁 backend/                          # Django REST Framework Backend
│   ├── 📁 todo_project/                 # Main project settings
│   │   ├── __init__.py
│   │   ├── settings.py                  # Django configuration
│   │   ├── urls.py                      # Main URL routing
│   │   ├── wsgi.py                      # WSGI configuration
│   │   └── asgi.py                      # ASGI configuration
│   │
│   ├── 📁 tasks/                        # Tasks app
│   │   ├── models.py                    # Task, Category, Tag models
│   │   ├── views.py                     # API views
│   │   ├── serializers.py               # Data serializers
│   │   ├── urls.py                      # Task URLs
│   │   └── admin.py                     # Admin configuration
│   │
│   ├── 📁 users/                        # Users app
│   │   ├── views.py                     # Auth views
│   │   ├── serializers.py               # User serializers
│   │   └── urls.py                      # Auth URLs
│   │
│   ├── manage.py                        # Django management
│   ├── requirements.txt                 # Python dependencies
│   ├── SETUP.md                         # Backend setup guide
│   └── .gitignore
│
├── 📁 frontend/                         # React Frontend
│   ├── 📁 public/
│   │   ├── index.html
│   │   └── manifest.json
│   │
│   ├── 📁 src/
│   │   ├── 📁 components/
│   │   │   ├── 📁 Auth/
│   │   │   │   ├── Login.js             # Login component
│   │   │   │   ├── Register.js          # Registration component
│   │   │   │   └── Auth.css
│   │   │   │
│   │   │   ├── 📁 Dashboard/
│   │   │   │   ├── Dashboard.js         # Main dashboard
│   │   │   │   └── Dashboard.css
│   │   │   │
│   │   │   ├── 📁 Header/
│   │   │   │   ├── Header.js            # Top navigation
│   │   │   │   └── Header.css
│   │   │   │
│   │   │   ├── 📁 Sidebar/
│   │   │   │   ├── Sidebar.js           # Left sidebar
│   │   │   │   └── Sidebar.css
│   │   │   │
│   │   │   ├── 📁 Tasks/
│   │   │   │   ├── TaskList.js          # Task list view
│   │   │   │   ├── TaskItem.js          # Individual task
│   │   │   │   ├── TaskForm.js          # Create/edit form
│   │   │   │   └── *.css
│   │   │   │
│   │   │   └── 📁 Stats/
│   │   │       ├── StatsCard.js         # Statistics display
│   │   │       └── StatsCard.css
│   │   │
│   │   ├── 📁 context/
│   │   │   ├── AuthContext.js           # Authentication state
│   │   │   └── ThemeContext.js          # Theme state
│   │   │
│   │   ├── 📁 utils/
│   │   │   └── api.js                   # API client
│   │   │
│   │   ├── App.js                       # Main app component
│   │   ├── App.css
│   │   ├── index.js                     # App entry point
│   │   └── index.css                    # Global styles
│   │
│   ├── package.json                     # Node dependencies
│   ├── SETUP.md                         # Frontend setup guide
│   └── .gitignore
│
├── 📄 README.md                         # Main documentation
├── 📄 QUICKSTART.md                     # Quick start guide
├── 📄 API_DOCUMENTATION.md              # API reference
├── 📄 FEATURES.md                       # Features checklist
└── 📄 .gitignore                        # Git ignore rules
```

---

## 🏗️ Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                         USER INTERFACE                       │
│                     (React Components)                       │
└─────────────────────────────────────────────────────────────┘
                              │
                              │ HTTP/HTTPS
                              │
┌─────────────────────────────────────────────────────────────┐
│                      API GATEWAY LAYER                       │
│                    (axios interceptors)                      │
└─────────────────────────────────────────────────────────────┘
                              │
                              │ REST API Calls
                              │
┌─────────────────────────────────────────────────────────────┐
│                   DJANGO REST FRAMEWORK                      │
│                     (Backend API)                            │
│                                                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐    │
│  │ Auth Views   │  │ Task Views   │  │ Category/Tag │    │
│  │              │  │              │  │ Views        │    │
│  └──────────────┘  └──────────────┘  └──────────────┘    │
│                                                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐    │
│  │ Serializers  │  │ Permissions  │  │ Filters      │    │
│  └──────────────┘  └──────────────┘  └──────────────┘    │
└─────────────────────────────────────────────────────────────┘
                              │
                              │ ORM Queries
                              │
┌─────────────────────────────────────────────────────────────┐
│                      DATABASE LAYER                          │
│                      (SQLite / PostgreSQL)                   │
│                                                              │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐  │
│  │  Users   │  │  Tasks   │  │Categories│  │   Tags   │  │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘  │
└─────────────────────────────────────────────────────────────┘
```

---

## 🔐 Authentication Flow

```
┌──────────┐                 ┌──────────┐                 ┌──────────┐
│          │                 │          │                 │          │
│  Client  │────Register────▶│  Backend │────Response────▶│  Client  │
│          │◀───Tokens───────│          │                 │          │
│          │                 │          │                 │          │
└──────────┘                 └──────────┘                 └──────────┘
                                   │
                                   │ Store in DB
                                   ▼
                            ┌──────────┐
                            │ Database │
                            └──────────┘

Login Flow:
1. User submits credentials
2. Backend validates credentials
3. Backend generates JWT tokens (access + refresh)
4. Tokens sent to client
5. Client stores tokens in localStorage
6. Access token used for API requests
7. Refresh token used to get new access token when expired
```

---

## 📡 API Request Flow

```
┌────────────────────────────────────────────────────────────┐
│ 1. User Action (e.g., Create Task)                        │
└────────────────────────────────────────────────────────────┘
                         │
                         ▼
┌────────────────────────────────────────────────────────────┐
│ 2. React Component calls API function                     │
└────────────────────────────────────────────────────────────┘
                         │
                         ▼
┌────────────────────────────────────────────────────────────┐
│ 3. Axios Interceptor adds JWT token to request            │
└────────────────────────────────────────────────────────────┘
                         │
                         ▼
┌────────────────────────────────────────────────────────────┐
│ 4. Request sent to Django backend                         │
└────────────────────────────────────────────────────────────┘
                         │
                         ▼
┌────────────────────────────────────────────────────────────┐
│ 5. Django validates JWT token                             │
└────────────────────────────────────────────────────────────┘
                         │
                         ▼
┌────────────────────────────────────────────────────────────┐
│ 6. View processes request & queries database              │
└────────────────────────────────────────────────────────────┘
                         │
                         ▼
┌────────────────────────────────────────────────────────────┐
│ 7. Serializer formats data                                │
└────────────────────────────────────────────────────────────┘
                         │
                         ▼
┌────────────────────────────────────────────────────────────┐
│ 8. Response sent back to client                           │
└────────────────────────────────────────────────────────────┘
                         │
                         ▼
┌────────────────────────────────────────────────────────────┐
│ 9. Component updates state & UI re-renders                │
└────────────────────────────────────────────────────────────┘
```

---

## 🗄️ Database Schema

```sql
┌─────────────────┐
│   auth_user     │
├─────────────────┤
│ id              │──┐
│ username        │  │
│ email           │  │
│ password        │  │
│ first_name      │  │
│ last_name       │  │
│ date_joined     │  │
└─────────────────┘  │
                     │
                     │
    ┌────────────────┴─────────────────┬──────────────────────┐
    │                                  │                      │
    ▼                                  ▼                      ▼
┌─────────────────┐            ┌─────────────────┐    ┌─────────────────┐
│   Category      │            │      Task       │    │      Tag        │
├─────────────────┤            ├─────────────────┤    ├─────────────────┤
│ id              │◀───────┐   │ id              │    │ id              │
│ name            │        │   │ title           │    │ name            │
│ color           │        │   │ description     │    │ user_id (FK)    │
│ user_id (FK)    │        └───│ category_id(FK) │    │ created_at      │
│ created_at      │            │ priority        │    └─────────────────┘
└─────────────────┘            │ due_date        │            │
                               │ completed       │            │
                               │ completed_at    │            │
                               │ created_at      │            │
                               │ updated_at      │            │
                               │ order           │            │
                               │ user_id (FK)    │            │
                               └─────────────────┘            │
                                       │                      │
                                       └──────────────────────┘
                                              M:N
                                         task_tags table
```

---

## 🎨 Component Hierarchy

```
App
├── Router
│   ├── Auth Routes
│   │   ├── Login
│   │   └── Register
│   │
│   └── Protected Routes
│       └── Dashboard
│           ├── Sidebar
│           │   ├── Filter Options
│           │   └── Category Manager
│           │
│           ├── Header
│           │   ├── Search Bar
│           │   ├── Theme Toggle
│           │   └── User Menu
│           │
│           └── Main Content
│               ├── Stats Card
│               ├── Task Form (Modal)
│               └── Task List
│                   └── Task Item (multiple)
```

---

## 🔄 State Management

```
┌──────────────────────────────────────────────────────────┐
│                    Context Providers                      │
├──────────────────────────────────────────────────────────┤
│                                                           │
│  ┌────────────────────┐      ┌────────────────────┐    │
│  │   AuthContext      │      │   ThemeContext     │    │
│  ├────────────────────┤      ├────────────────────┤    │
│  │ - user             │      │ - darkMode         │    │
│  │ - login()          │      │ - toggleTheme()    │    │
│  │ - register()       │      └────────────────────┘    │
│  │ - logout()         │                                 │
│  │ - loading          │                                 │
│  └────────────────────┘                                 │
│                                                           │
└──────────────────────────────────────────────────────────┘
                         │
                         │ Provides to
                         ▼
┌──────────────────────────────────────────────────────────┐
│                    All Components                         │
└──────────────────────────────────────────────────────────┘

Component State (useState):
- Dashboard: tasks, categories, tags, filters, stats
- TaskForm: formData, loading
- Sidebar: showCategoryForm, newCategory
- Header: searchQuery
```

---

## 🚀 Data Flow Example: Creating a Task

```
1. User fills TaskForm
         ↓
2. Form submission triggers handleCreateTask()
         ↓
3. Dashboard makes API call: POST /api/tasks/
         ↓
4. Request interceptor adds JWT token
         ↓
5. Django receives request
         ↓
6. JWT Authentication middleware validates token
         ↓
7. TaskViewSet.create() processes request
         ↓
8. TaskSerializer validates data
         ↓
9. Task model instance created in database
         ↓
10. Serializer formats response
         ↓
11. Response sent back to frontend
         ↓
12. Dashboard updates tasks state
         ↓
13. TaskList re-renders with new task
         ↓
14. Toast notification shows success
         ↓
15. Stats refresh to show updated counts
```

---

## 🎯 Key Technologies & Their Roles

| Technology | Role | Why Used |
|------------|------|----------|
| **Django** | Backend Framework | Robust, scalable, batteries-included |
| **DRF** | API Framework | Best REST API framework for Django |
| **JWT** | Authentication | Stateless, secure token-based auth |
| **React** | Frontend Framework | Component-based, efficient rendering |
| **Axios** | HTTP Client | Promise-based, interceptor support |
| **Context API** | State Management | Built-in, simple for this scale |
| **CSS Variables** | Theming | Native, performant theme switching |
| **SQLite** | Database (Dev) | Simple, zero-config for development |

---

## 📈 Performance Considerations

### Backend
- Pagination on list endpoints (20 items per page)
- Database query optimization with select_related/prefetch_related
- Token-based auth (no session overhead)
- Efficient serializers

### Frontend
- React.memo for expensive components
- Lazy loading for routes
- Debounced search
- Optimistic UI updates
- CSS animations using transforms (GPU accelerated)

---

## 🔒 Security Measures

1. **JWT Authentication**: Secure token-based auth
2. **Password Hashing**: bcrypt via Django
3. **CORS Configuration**: Controlled origin access
4. **CSRF Protection**: Django built-in
5. **SQL Injection Protection**: ORM parameterized queries
6. **XSS Prevention**: React auto-escaping
7. **Token Expiry**: Short-lived access tokens
8. **Secure Cookies**: HttpOnly, Secure flags (production)

---

## 🎨 Design System

### Colors
- Primary: #6366f1 (Indigo)
- Success: #10b981 (Green)
- Warning: #f59e0b (Amber)
- Danger: #ef4444 (Red)

### Typography
- System fonts for performance
- Font weights: 400, 500, 600, 700

### Spacing
- Base unit: 0.25rem (4px)
- Scale: 0.5rem, 1rem, 1.5rem, 2rem

### Animations
- Duration: 300ms
- Easing: ease-in-out
- GPU-accelerated transforms

---

**This architecture supports:**
✅ Scalability
✅ Maintainability
✅ Security
✅ Performance
✅ User Experience
