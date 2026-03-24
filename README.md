# 🚀 AI-Powered Quiz API

A scalable backend system for generating, managing, and analyzing quizzes using Django REST Framework and PostgreSQL.

---

## 📌 Project Overview

This project is a RESTful API for a quiz application that supports:

* User authentication (JWT-based)
* Dynamic quiz generation
* Question management
* Quiz attempts and scoring
* Performance tracking

The system is designed with clean architecture, efficient database relationships, and scalable backend practices.

---

## 🛠️ Tech Stack

* **Backend:** Django, Django REST Framework
* **Database:** PostgreSQL (Production), SQLite (Development)
* **Authentication:** JWT (SimpleJWT)
* **Deployment:** Railway
* **Server:** Gunicorn

---

## ⚙️ Features

### 🔐 Authentication

* User registration and login
* JWT-based secure authentication

### 🧠 Quiz System

* Create quizzes with topic, difficulty, and question count
* Dynamic question generation (simulated AI logic)

### ❓ Questions

* Automatically generated questions per quiz
* Secure API (correct answers hidden)

### 📝 Attempts & Scoring

* Start quiz attempts
* Submit answers
* Automatic score calculation

### 📊 Analytics (Basic)

* Track attempts
* Store scores
* Evaluate performance

---

## 🗂️ Database Design

### Entities:

* **User**
* **Quiz**
* **Question**
* **Attempt**
* **Answer**

### Relationships:

* A user can create multiple quizzes
* A quiz contains multiple questions
* A user can have multiple attempts
* Each attempt contains multiple answers

---

## 🔌 API Endpoints

### 🔐 Auth

* `POST /api/register/` → Register user
* `POST /api/login/` → Get JWT token

---

### 🧠 Quiz

* `POST /api/quizzes/create/` → Create quiz
* `GET /api/quizzes/` → List quizzes
* `GET /api/quizzes/<id>/questions/` → Get questions

---

### 📝 Attempts

* `POST /api/attempts/start/` → Start attempt
* `PUT /api/attempts/<id>/submit/` → Submit answers

---

## 📦 Example Requests

### Create Quiz

```json
{
  "topic": "Machine Learning",
  "difficulty": "easy",
  "question_count": 3
}
```

---

### Submit Attempt

```json
{
  "answers": [
    {
      "question": 1,
      "selected_answer": "A"
    }
  ]
}
```

---

## 🧠 Design Decisions

* Used **DRF generic views** for clean and reusable API structure
* Separated **business logic (views)** and **validation (serializers)**
* Used **read_only fields** to avoid unintended updates
* Handled nested data manually to overcome DRF limitations
* Designed normalized database schema for scalability

---

## ⚡ Performance Considerations

* Efficient query usage with relationships
* Minimal data exposure (hiding correct answers)
* Scalable architecture for future caching and async tasks

---

## 🔐 Security

* JWT authentication for protected endpoints
* Input validation using serializers
* Restricted access using permission classes

---

## 🚀 Deployment

The project is deployed using Railway with PostgreSQL.

### Steps:

1. Push code to GitHub
2. Connect repo to Railway
3. Add PostgreSQL plugin
4. Configure environment variables
5. Run migrations
6. Deploy using Gunicorn

---

## 🧪 Testing

Tested using:

* Thunder Client (VS Code)
* API endpoint validation
* Manual request-response testing

---

## ⚠️ Challenges & Solutions

| Challenge                       | Solution                              |
| ------------------------------- | ------------------------------------- |
| Nested serializer update issues | Handled logic in views                |
| JWT authentication setup        | Used SimpleJWT                        |
| Database constraints errors     | Fixed serializer configuration        |
| Deployment issues               | Configured Gunicorn and env variables |

---

## 📈 Future Improvements

* Integrate real AI (OpenAI/Gemini) for question generation
* Add advanced analytics dashboard
* Implement caching (Redis)
* Add pagination and filtering
* Improve test coverage

---

## 👨‍💻 Author

**Rithumiga N**
Backend Developer | Cybersecurity Student

---

## 🎯 Conclusion

This project demonstrates strong backend development skills including API design, database modeling, authentication, and deployment.

---

⭐ If you found this useful, feel free to star the repository!
