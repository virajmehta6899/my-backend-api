# 📋 Task Management API

A RESTful API built with Flask for managing tasks with user authentication. Perfect for task management applications, to-do apps, and project tracking systems.

## ✨ Features

- 🔐 **User Authentication** - JWT-based authentication system
- ✅ **Complete CRUD Operations** - Create, Read, Update, Delete tasks
- 🏷️ **Task Categories** - Status (pending, in_progress, completed) and Priority (low, medium, high)
- 📊 **Statistics Dashboard** - Get task statistics and insights
- 🔍 **Filtering & Search** - Filter tasks by status and priority
- 🛡️ **Secure** - Password hashing with bcrypt, JWT tokens
- 📱 **CORS Enabled** - Ready for frontend integration
- 🗄️ **Database** - SQLite (easily switch to MySQL/PostgreSQL)

## 🛠️ Tech Stack

- **Framework**: Flask 3.0
- **Database**: SQLite (SQLAlchemy ORM)
- **Authentication**: JWT (Flask-JWT-Extended)
- **Password Security**: bcrypt
- **Python Version**: 3.8+

## 📦 Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Setup Instructions

1. **Clone the repository**
```bash
git clone <your-repo-url>
cd task-management-api
```

2. **Create a virtual environment** (recommended)
```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On Mac/Linux
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**
```bash
# Copy the .env file and update JWT_SECRET_KEY
cp .env .env.local
```

5. **Run the application**
```bash
python app.py
```

The API will be available at `http://localhost:5000`

## 📚 API Documentation

### Base URL
```
http://localhost:5000
```

### Authentication Endpoints

#### 1. Register User
**POST** `/api/auth/register`

Request body:
```json
{
  "username": "johndoe",
  "email": "john@example.com",
  "password": "securepassword123"
}
```

Response (201 Created):
```json
{
  "message": "User registered successfully",
  "user": {
    "id": 1,
    "username": "johndoe",
    "email": "john@example.com",
    "created_at": "2024-01-15T10:30:00"
  }
}
```

#### 2. Login
**POST** `/api/auth/login`

Request body:
```json
{
  "username": "johndoe",
  "password": "securepassword123"
}
```

Response (200 OK):
```json
{
  "message": "Login successful",
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user": {
    "id": 1,
    "username": "johndoe",
    "email": "john@example.com",
    "created_at": "2024-01-15T10:30:00"
  }
}
```

#### 3. Get Current User
**GET** `/api/auth/me`

Headers:
```
Authorization: Bearer <your_access_token>
```

Response (200 OK):
```json
{
  "user": {
    "id": 1,
    "username": "johndoe",
    "email": "john@example.com",
    "created_at": "2024-01-15T10:30:00"
  }
}
```

### Task Endpoints

All task endpoints require authentication (JWT token in Authorization header).

#### 4. Get All Tasks
**GET** `/api/tasks`

Optional query parameters:
- `status` - Filter by status (pending, in_progress, completed)
- `priority` - Filter by priority (low, medium, high)

Example: `GET /api/tasks?status=pending&priority=high`

Headers:
```
Authorization: Bearer <your_access_token>
```

Response (200 OK):
```json
{
  "tasks": [
    {
      "id": 1,
      "title": "Complete project documentation",
      "description": "Write comprehensive API documentation",
      "status": "in_progress",
      "priority": "high",
      "due_date": "2024-01-20T18:00:00",
      "created_at": "2024-01-15T10:30:00",
      "updated_at": "2024-01-15T10:30:00",
      "user_id": 1
    }
  ],
  "count": 1
}
```

#### 5. Get Single Task
**GET** `/api/tasks/<task_id>`

Headers:
```
Authorization: Bearer <your_access_token>
```

Response (200 OK):
```json
{
  "task": {
    "id": 1,
    "title": "Complete project documentation",
    "description": "Write comprehensive API documentation",
    "status": "in_progress",
    "priority": "high",
    "due_date": "2024-01-20T18:00:00",
    "created_at": "2024-01-15T10:30:00",
    "updated_at": "2024-01-15T10:30:00",
    "user_id": 1
  }
}
```

#### 6. Create Task
**POST** `/api/tasks`

Headers:
```
Authorization: Bearer <your_access_token>
```

Request body:
```json
{
  "title": "Complete project documentation",
  "description": "Write comprehensive API documentation",
  "status": "pending",
  "priority": "high",
  "due_date": "2024-01-20T18:00:00"
}
```

Response (201 Created):
```json
{
  "message": "Task created successfully",
  "task": {
    "id": 1,
    "title": "Complete project documentation",
    "description": "Write comprehensive API documentation",
    "status": "pending",
    "priority": "high",
    "due_date": "2024-01-20T18:00:00",
    "created_at": "2024-01-15T10:30:00",
    "updated_at": "2024-01-15T10:30:00",
    "user_id": 1
  }
}
```

#### 7. Update Task
**PUT** `/api/tasks/<task_id>`

Headers:
```
Authorization: Bearer <your_access_token>
```

Request body (all fields optional):
```json
{
  "title": "Updated title",
  "description": "Updated description",
  "status": "completed",
  "priority": "medium",
  "due_date": "2024-01-25T18:00:00"
}
```

Response (200 OK):
```json
{
  "message": "Task updated successfully",
  "task": {
    "id": 1,
    "title": "Updated title",
    "description": "Updated description",
    "status": "completed",
    "priority": "medium",
    "due_date": "2024-01-25T18:00:00",
    "created_at": "2024-01-15T10:30:00",
    "updated_at": "2024-01-16T14:20:00",
    "user_id": 1
  }
}
```

#### 8. Delete Task
**DELETE** `/api/tasks/<task_id>`

Headers:
```
Authorization: Bearer <your_access_token>
```

Response (200 OK):
```json
{
  "message": "Task deleted successfully"
}
```

#### 9. Get Task Statistics
**GET** `/api/tasks/stats`

Headers:
```
Authorization: Bearer <your_access_token>
```

Response (200 OK):
```json
{
  "total_tasks": 15,
  "by_status": {
    "pending": 5,
    "in_progress": 7,
    "completed": 3
  },
  "by_priority": {
    "high": 4,
    "medium": 8,
    "low": 3
  }
}
```

## 🧪 Testing with cURL

### Register a user
```bash
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username":"testuser","email":"test@example.com","password":"password123"}'
```

### Login
```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"testuser","password":"password123"}'
```

### Create a task (replace TOKEN with your JWT token)
```bash
curl -X POST http://localhost:5000/api/tasks \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer TOKEN" \
  -d '{"title":"My first task","description":"Testing the API","priority":"high"}'
```

### Get all tasks
```bash
curl -X GET http://localhost:5000/api/tasks \
  -H "Authorization: Bearer TOKEN"
```

## 🧪 Testing with Postman

1. Import the API endpoints into Postman
2. Create an environment variable `base_url` = `http://localhost:5000`
3. Create an environment variable `token` to store your JWT token
4. Use `{{base_url}}` and `{{token}}` in your requests

**Setting up Authorization:**
- Type: Bearer Token
- Token: `{{token}}`

## 📁 Project Structure

```
task-management-api/
├── app.py              # Main application file
├── requirements.txt    # Python dependencies
├── .env               # Environment variables (not in git)
├── .gitignore         # Git ignore file
├── README.md          # Documentation
└── tasks.db           # SQLite database (auto-generated)
```

## 🗄️ Database Schema

### Users Table
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    username VARCHAR(80) UNIQUE NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

### Tasks Table
```sql
CREATE TABLE tasks (
    id INTEGER PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    description TEXT,
    status VARCHAR(20) DEFAULT 'pending',
    priority VARCHAR(20) DEFAULT 'medium',
    due_date DATETIME,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    user_id INTEGER NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
```

## 🔒 Security Features

- ✅ Password hashing with bcrypt
- ✅ JWT-based authentication
- ✅ Token expiration (24 hours)
- ✅ CORS protection
- ✅ SQL injection prevention (SQLAlchemy ORM)
- ✅ Input validation
- ✅ Error handling

## 🚀 Deployment

### Deploy to Render (Free)

1. Create a `render.yaml` file
2. Push to GitHub
3. Connect to Render
4. Deploy automatically

### Deploy to Railway (Free)

1. Push to GitHub
2. Connect Railway to your repo
3. Set environment variables
4. Deploy

### Deploy to Heroku

```bash
# Install Heroku CLI and login
heroku login

# Create new app
heroku create your-app-name

# Push to Heroku
git push heroku main

# Set environment variables
heroku config:set JWT_SECRET_KEY=your-secret-key
```

## 🔄 Switching to MySQL

1. Install MySQL adapter:
```bash
pip install pymysql
```

2. Update `app.py`:
```python
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://username:password@localhost/taskdb'
```

3. Create database:
```sql
CREATE DATABASE taskdb;
```

## 📝 Future Enhancements

- [ ] Task categories/tags
- [ ] Task sharing between users
- [ ] File attachments
- [ ] Email notifications
- [ ] Task comments
- [ ] Recurring tasks
- [ ] Task templates
- [ ] Activity logs

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is open source and available under the MIT License.

## 👨‍💻 Author

Built by [Your Name]
- GitHub: [@yourusername]
- Email: your.email@example.com

## 🙏 Acknowledgments

- Flask documentation
- SQLAlchemy documentation
- JWT.io

---

**Made with ❤️ for freelancers and developers**
