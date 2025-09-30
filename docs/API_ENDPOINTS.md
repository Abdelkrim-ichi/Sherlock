# 🕵️‍♂️ Subscription Sherlock - All API Endpoints

## 🎯 **Complete API Reference**

Your Subscription Sherlock application has the following endpoints:

## 📍 **Base URL:** `http://localhost:8000`

---

## 🔐 **Authentication Endpoints** (`/auth`)

### **POST** `/auth/register`
- **Description**: Register a new user
- **Request Body**: 
  ```json
  {
    "email": "user@example.com",
    "password": "your_password"
  }
  ```
- **Response**: User registration confirmation
- **Status**: `201 Created`

### **POST** `/auth/token`
- **Description**: Login and get access token
- **Request Body**: 
  ```json
  {
    "username": "user@example.com",
    "password": "your_password"
  }
  ```
- **Response**: 
  ```json
  {
    "access_token": "jwt_token_here",
    "token_type": "bearer"
  }
  ```
- **Status**: `200 OK`

---

## 👤 **User Management Endpoints** (`/users`)

### **POST** `/users/`
- **Description**: Create a new user (admin only)
- **Authentication**: Required
- **Request Body**:
  ```json
  {
    "email": "user@example.com",
    "password": "password",
    "first_name": "John",
    "last_name": "Doe",
    "role": "BASIC"
  }
  ```
- **Response**: User details
- **Status**: `201 Created`

### **GET** `/users/me`
- **Description**: Get current user profile
- **Authentication**: Required (Bearer token)
- **Response**: Current user details
- **Status**: `200 OK`

### **PATCH** `/users/me`
- **Description**: Update current user profile
- **Authentication**: Required (Bearer token)
- **Request Body**:
  ```json
  {
    "first_name": "John",
    "last_name": "Doe",
    "email": "newemail@example.com"
  }
  ```
- **Response**: Updated user details
- **Status**: `200 OK`

---

## 📋 **Subscription Management Endpoints** (`/subscriptions`)

### **POST** `/subscriptions/`
- **Description**: Create a new subscription
- **Authentication**: Required (Bearer token)
- **Request Body**:
  ```json
  {
    "name": "Netflix",
    "amount": 15.99,
    "currency": "EUR",
    "billing_cycle": "MONTHLY",
    "start_date": "2024-01-01",
    "renewal_date": "2024-02-01",
    "category": "Entertainment",
    "notes": "Monthly Netflix subscription"
  }
  ```
- **Response**: Created subscription details
- **Status**: `201 Created`

### **GET** `/subscriptions/`
- **Description**: Get all user subscriptions
- **Authentication**: Required (Bearer token)
- **Response**: List of user subscriptions
- **Status**: `200 OK`

### **GET** `/subscriptions/upcoming`
- **Description**: Get upcoming subscription renewals
- **Authentication**: Required (Bearer token)
- **Query Parameters**:
  - `days` (optional): Number of days to look ahead (default: 7)
- **Response**: List of upcoming renewals
- **Status**: `200 OK`

---

## 🏥 **System Endpoints**

### **GET** `/`
- **Description**: Root endpoint
- **Response**: 
  ```json
  {
    "message": "Subscription Sherlock API",
    "status": "running"
  }
  ```
- **Status**: `200 OK`

### **GET** `/health`
- **Description**: Health check endpoint
- **Response**: 
  ```json
  {
    "status": "healthy",
    "message": "Subscription Sherlock is running"
  }
  ```
- **Status**: `200 OK`

### **GET** `/docs`
- **Description**: Interactive API documentation (Swagger UI)
- **Response**: HTML documentation interface
- **Status**: `200 OK`

### **GET** `/redoc`
- **Description**: Alternative API documentation (ReDoc)
- **Response**: HTML documentation interface
- **Status**: `200 OK`

---

## 🔑 **Authentication Flow**

### **1. Register a User:**
```bash
POST /auth/register
{
  "email": "user@example.com",
  "password": "password123"
}
```

### **2. Login:**
```bash
POST /auth/token
{
  "username": "user@example.com",
  "password": "password123"
}
```

### **3. Use Token in Requests:**
```bash
Authorization: Bearer your_jwt_token_here
```

---

## 📊 **Example Usage**

### **Create a Subscription:**
```bash
POST /subscriptions/
Authorization: Bearer your_token
{
  "name": "Spotify",
  "amount": 9.99,
  "currency": "EUR",
  "billing_cycle": "MONTHLY",
  "start_date": "2024-01-01",
  "renewal_date": "2024-02-01",
  "category": "Music",
  "notes": "Premium subscription"
}
```

### **Get All Subscriptions:**
```bash
GET /subscriptions/
Authorization: Bearer your_token
```

### **Get Upcoming Renewals:**
```bash
GET /subscriptions/upcoming?days=14
Authorization: Bearer your_token
```

---

## 🎯 **Total Endpoints: 8**

- **Authentication**: 2 endpoints
- **User Management**: 3 endpoints  
- **Subscription Management**: 3 endpoints
- **System**: 2 endpoints

## 🚀 **Start Your Application:**

```bash
python simple_main.py
```

Then access: `http://localhost:8000/docs` for interactive API documentation! 🕵️‍♂️✨
