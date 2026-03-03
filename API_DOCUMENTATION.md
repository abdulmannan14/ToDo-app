# 📡 API Documentation

Complete API reference for the Todo Application backend.

## Base URL
```
http://localhost:8000/api
```

## Authentication

All endpoints except registration and login require authentication using JWT tokens.

Include the token in the Authorization header:
```
Authorization: Bearer <your_access_token>
```

---

## 🔐 Authentication Endpoints

### Register User
**POST** `/auth/register/`

Create a new user account.

**Request Body:**
```json
{
  "username": "johndoe",
  "email": "john@example.com",
  "password": "securepassword123",
  "first_name": "John",
  "last_name": "Doe"
}
```

**Response (201 Created):**
```json
{
  "user": {
    "id": 1,
    "username": "johndoe",
    "email": "john@example.com",
    "first_name": "John",
    "last_name": "Doe"
  },
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

---

### Login
**POST** `/auth/login/`

Authenticate user and get tokens.

**Request Body:**
```json
{
  "username": "johndoe",
  "password": "securepassword123"
}
```

**Response (200 OK):**
```json
{
  "user": {
    "id": 1,
    "username": "johndoe",
    "email": "john@example.com",
    "first_name": "John",
    "last_name": "Doe"
  },
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

---

### Refresh Token
**POST** `/auth/token/refresh/`

Get a new access token using refresh token.

**Request Body:**
```json
{
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

**Response (200 OK):**
```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

---

### Logout
**POST** `/auth/logout/`

Logout user and blacklist refresh token.

**Request Body:**
```json
{
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

**Response (205 Reset Content)**

---

### Get User Profile
**GET** `/auth/profile/`

Get current user's profile information.

**Response (200 OK):**
```json
{
  "id": 1,
  "username": "johndoe",
  "email": "john@example.com",
  "first_name": "John",
  "last_name": "Doe",
  "date_joined": "2024-01-01T00:00:00Z"
}
```

---

## 📝 Task Endpoints

### List Tasks
**GET** `/tasks/`

Get all tasks for authenticated user with optional filtering.

**Query Parameters:**
- `completed` (boolean): Filter by completion status
- `priority` (string): Filter by priority (low, medium, high)
- `category` (int): Filter by category ID
- `tag` (int): Filter by tag ID
- `search` (string): Search in title and description
- `ordering` (string): Order results (e.g., `-created_at`, `due_date`)

**Example Request:**
```
GET /tasks/?completed=false&priority=high&search=urgent
```

**Response (200 OK):**
```json
{
  "count": 10,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "title": "Complete project proposal",
      "category": 1,
      "category_name": "Work",
      "category_color": "#6366f1",
      "priority": "high",
      "due_date": "2024-12-31T23:59:59Z",
      "completed": false,
      "created_at": "2024-01-01T10:00:00Z",
      "tag_count": 2
    }
  ]
}
```

---

### Create Task
**POST** `/tasks/`

Create a new task.

**Request Body:**
```json
{
  "title": "Complete project proposal",
  "description": "Write and submit the Q4 project proposal",
  "category": 1,
  "priority": "high",
  "due_date": "2024-12-31T23:59:59Z",
  "tag_ids": [1, 2]
}
```

**Response (201 Created):**
```json
{
  "id": 1,
  "title": "Complete project proposal",
  "description": "Write and submit the Q4 project proposal",
  "category": 1,
  "category_name": "Work",
  "category_color": "#6366f1",
  "priority": "high",
  "due_date": "2024-12-31T23:59:59Z",
  "completed": false,
  "completed_at": null,
  "created_at": "2024-01-01T10:00:00Z",
  "updated_at": "2024-01-01T10:00:00Z",
  "order": 0,
  "tags": [
    {
      "id": 1,
      "name": "urgent",
      "created_at": "2024-01-01T09:00:00Z"
    }
  ]
}
```

---

### Get Task Details
**GET** `/tasks/{id}/`

Get details of a specific task.

**Response (200 OK):**
```json
{
  "id": 1,
  "title": "Complete project proposal",
  "description": "Write and submit the Q4 project proposal",
  "category": 1,
  "category_name": "Work",
  "category_color": "#6366f1",
  "priority": "high",
  "due_date": "2024-12-31T23:59:59Z",
  "completed": false,
  "completed_at": null,
  "created_at": "2024-01-01T10:00:00Z",
  "updated_at": "2024-01-01T10:00:00Z",
  "order": 0,
  "tags": []
}
```

---

### Update Task
**PATCH** `/tasks/{id}/`

Update a task (partial update).

**Request Body:**
```json
{
  "title": "Updated title",
  "priority": "medium",
  "completed": true
}
```

**Response (200 OK):**
Returns the updated task object.

---

### Delete Task
**DELETE** `/tasks/{id}/`

Delete a task.

**Response (204 No Content)**

---

### Toggle Task Completion
**POST** `/tasks/{id}/toggle_complete/`

Toggle the completion status of a task.

**Response (200 OK):**
Returns the updated task object with toggled completion status.

---

### Get Task Statistics
**GET** `/tasks/stats/`

Get statistics about user's tasks.

**Response (200 OK):**
```json
{
  "total": 25,
  "completed": 15,
  "pending": 10,
  "high_priority": 3
}
```

---

## 📁 Category Endpoints

### List Categories
**GET** `/tasks/categories/`

Get all categories for authenticated user.

**Response (200 OK):**
```json
{
  "count": 5,
  "results": [
    {
      "id": 1,
      "name": "Work",
      "color": "#6366f1",
      "created_at": "2024-01-01T09:00:00Z",
      "task_count": 12
    }
  ]
}
```

---

### Create Category
**POST** `/tasks/categories/`

Create a new category.

**Request Body:**
```json
{
  "name": "Personal",
  "color": "#10b981"
}
```

**Response (201 Created):**
```json
{
  "id": 2,
  "name": "Personal",
  "color": "#10b981",
  "created_at": "2024-01-01T10:00:00Z",
  "task_count": 0
}
```

---

### Update Category
**PATCH** `/tasks/categories/{id}/`

Update a category.

**Request Body:**
```json
{
  "name": "Work Projects",
  "color": "#ef4444"
}
```

**Response (200 OK):**
Returns the updated category object.

---

### Delete Category
**DELETE** `/tasks/categories/{id}/`

Delete a category.

**Response (204 No Content)**

---

## 🏷️ Tag Endpoints

### List Tags
**GET** `/tasks/tags/`

Get all tags for authenticated user.

**Response (200 OK):**
```json
{
  "count": 8,
  "results": [
    {
      "id": 1,
      "name": "urgent",
      "created_at": "2024-01-01T09:00:00Z"
    }
  ]
}
```

---

### Create Tag
**POST** `/tasks/tags/`

Create a new tag.

**Request Body:**
```json
{
  "name": "important"
}
```

**Response (201 Created):**
```json
{
  "id": 2,
  "name": "important",
  "created_at": "2024-01-01T10:00:00Z"
}
```

---

### Update Tag
**PATCH** `/tasks/tags/{id}/`

Update a tag.

**Request Body:**
```json
{
  "name": "very-important"
}
```

**Response (200 OK):**
Returns the updated tag object.

---

### Delete Tag
**DELETE** `/tasks/tags/{id}/`

Delete a tag.

**Response (204 No Content)**

---

## ⚠️ Error Responses

### 400 Bad Request
```json
{
  "field_name": [
    "Error message for this field"
  ]
}
```

### 401 Unauthorized
```json
{
  "detail": "Authentication credentials were not provided."
}
```

### 403 Forbidden
```json
{
  "detail": "You do not have permission to perform this action."
}
```

### 404 Not Found
```json
{
  "detail": "Not found."
}
```

### 500 Internal Server Error
```json
{
  "detail": "Internal server error"
}
```

---

## 🧪 Testing with cURL

### Register and Login
```bash
# Register
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{"username":"testuser","email":"test@example.com","password":"testpass123"}'

# Login
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"username":"testuser","password":"testpass123"}'
```

### Create Task
```bash
curl -X POST http://localhost:8000/api/tasks/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -d '{"title":"Test Task","priority":"high"}'
```

### Get Tasks
```bash
curl -X GET http://localhost:8000/api/tasks/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

---

## 📊 Rate Limiting

Currently no rate limiting is implemented. For production, consider implementing rate limiting using:
- Django REST Framework's built-in throttling
- Redis-based rate limiting
- API Gateway rate limiting

---

## 🔒 Security Best Practices

1. Always use HTTPS in production
2. Keep access tokens short-lived (default: 1 hour)
3. Store tokens securely (httpOnly cookies recommended)
4. Implement rate limiting
5. Validate and sanitize all inputs
6. Use CORS properly

---

## 📝 Notes

- All timestamps are in UTC
- Dates should be in ISO 8601 format
- Pagination is enabled for list endpoints (20 items per page)
- All list endpoints support ordering with `ordering` parameter
- Search is case-insensitive

---

For more information, visit the browsable API at: http://localhost:8000/api/
