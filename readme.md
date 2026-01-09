# 🚀 Role-Based User & Subscription Management

**Django REST Framework + React + Bootstrap**

---

## 📌 Project Description

This project implements a **Role-Based Authentication & Authorization System** with a **Subscription Module**.

It supports:

* Hierarchical user creation
* Role-based API & UI access
* Subscription management with **only one active subscription per user**
* Secure backend + protected frontend routes

---

## 🛠 Tech Stack

### Backend

* Python 3.13
* Django 6.x
* Django REST Framework
* JWT Authentication
* SQLite (default)

### Frontend

* React
* Axios
* Bootstrap 5

---

## 👤 User Roles

| Role        | Permissions                                    |
| ----------- | ---------------------------------------------- |
| SUPER_ADMIN | Create Admin & Sub Admin, manage everything    |
| ADMIN       | Create Sub Admin & Users, manage subscriptions |
| SUB_ADMIN   | Limited access                                 |
| USER        | Basic access                                   |

---

## 🔐 Role Rules

### User Creation

| Logged In As | Can Create       |
| ------------ | ---------------- |
| SUPER_ADMIN  | ADMIN, SUB_ADMIN |
| ADMIN        | SUB_ADMIN, USER  |
| SUB_ADMIN    | ❌                |
| USER         | ❌                |

---

## 💳 Subscription Rules

* A user **can have multiple subscriptions**
* **Only one subscription can be active**
* Creating a new subscription:

  * Automatically deactivates old one
* Subscription status can be enforced at:

  * Login
  * API level
  * Frontend routes

---

## ⚙️ Backend Setup (Django)

### 1️⃣ Clone Repository

```bash
git clone <repo-url>
cd backend
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate     # Windows
source venv/bin/activate # Linux/Mac
```

---

### 3️⃣ Install Dependencies

```bash
pip install django djangorestframework djangorestframework-simplejwt django-cors-headers
```

---

### 4️⃣ Migrate Database

```bash
python manage.py makemigrations
python manage.py migrate
```

---

### 5️⃣ Create Super Admin

```bash
python manage.py createsuperuser
```

Set role manually in Django Admin:

```
SUPER_ADMIN
```

---

### 6️⃣ Run Server

```bash
python manage.py runserver
```

Backend URL:

```
http://127.0.0.1:8000
```

---

## 🖥 Frontend Setup (React)

### 1️⃣ Navigate to Frontend

```bash
cd frontend
```

---

### 2️⃣ Install Dependencies

```bash
npm install
```

---

### 3️⃣ Start App

```bash
npm start
```

Frontend URL:

```
http://localhost:3000
```

---

## 🔑 Authentication Flow

1. User logs in
2. Backend validates credentials
3. JWT token generated
4. Response contains:

   * Token
   * User role
5. Frontend stores data in `localStorage`
6. Routes & UI rendered based on role

---

## 🔒 Authorization

### Backend

* Custom DRF permissions (`IsAdmin`, `IsSuperAdmin`)
* 401 → Unauthorized (no/invalid token)
* 403 → Forbidden (role restriction)

### Frontend

* Navbar items hidden by role
* Route protection
* Direct URL access blocked

---

## 👨‍💼 Admin APIs

| API                                 | Description            |
| ----------------------------------- | ---------------------- |
| POST `/api/login/`                  | Login                  |
| POST `/api/users/create/`           | Create user with role  |
| GET `/api/admin/users/`             | List Admin & Sub Admin |
| GET `/api/admin/users/{id}/`        | User details           |
| PATCH `/api/admin/users/{id}/edit/` | Edit Admin/Sub Admin   |
| POST `/api/subscriptions/create/`   | Create subscription    |
| GET `/api/subscriptions/`           | View all subscriptions |

---

## 🧩 Frontend Screens

* Login
* Dashboard (role-based)
* Create User
* User List
* Edit User
* Create Subscription
* Subscription List
* Navbar (permission-based)

All styled using **Bootstrap**.

---

## 🗃 Database Design

### User

* username
* email
* role

### Subscription

* user (ForeignKey)
* plan_name
* start_date
* end_date
* is_active

---

## 🧠 Common Issues Solved

### ❌ `User.DoesNotExist`

✔ Fixed by validating input and sending correct `user` field

### ❌ UNIQUE constraint error

✔ Fixed by allowing multiple subscriptions with `is_active` flag

### ❌ Role required during update

✔ Fixed using PATCH (partial update)

---

## 🧪 Testing

* APIs tested via browser / Postman
* Role validation tested with multiple users
* Subscription logic verified (auto-deactivation)


## 👨‍💻 Author

**Aman Dubey**
Software Developer

