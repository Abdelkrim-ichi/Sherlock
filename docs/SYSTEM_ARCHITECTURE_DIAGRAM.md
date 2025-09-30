# 🏗️ **SUBSCRIPTION SHERLOCK SYSTEM ARCHITECTURE**

## 🎯 **COMPLETE SYSTEM DIAGRAM**

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                           🌐 EXTERNAL WORLD                                    │
├─────────────────────────────────────────────────────────────────────────────────┤
│  📱 Postman/Client    📧 Email Service    💳 Stripe API    📱 SMS Service     │
└─────────────────────────────────────────────────────────────────────────────────┘
                                        │
                                        ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                        🔌 INTERFACE LAYER (HTTP)                               │
├─────────────────────────────────────────────────────────────────────────────────┤
│  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐ │
│  │   Auth Router   │  │   User Router   │  │Subscription Rtr│  │  Shared Deps    │ │
│  │                 │  │                 │  │                │  │                 │ │
│  │ POST /auth/     │  │ GET /users/me   │  │ POST /subs/    │  │ get_current_user│ │
│  │ POST /auth/     │  │ PUT /users/me   │  │ GET /subs/     │  │ oauth2_scheme   │ │
│  │ register        │  │                 │  │                │  │                 │ │
│  └─────────────────┘  └─────────────────┘  └─────────────────┘  └─────────────────┘ │
└─────────────────────────────────────────────────────────────────────────────────┘
                                        │
                                        ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                        🎮 CONTROLLERS LAYER                                    │
├─────────────────────────────────────────────────────────────────────────────────┤
│  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐                  │
│  │ Auth Controller│  │ User Controller │  │Subscription Ctrl│                  │
│  │                 │  │                 │  │                 │                  │
│  │ login()         │  │ create_user()   │  │ create_sub()    │                  │
│  │ register()      │  │ get_user()     │  │ get_subs()      │                  │
│  │                 │  │ update_user()   │  │                 │                  │
│  └─────────────────┘  └─────────────────┘  └─────────────────┘                  │
└─────────────────────────────────────────────────────────────────────────────────┘
                                        │
                                        ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                      🏢 APPLICATION LAYER                                      │
├─────────────────────────────────────────────────────────────────────────────────┤
│  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐ │
│  │   Auth Service │  │   User Service  │  │Subscription Svc │  │Notification Svc │ │
│  │                 │  │                 │  │                 │  │                 │ │
│  │ authenticate() │  │ create_user()   │  │ create_sub()    │  │ send_notif()    │ │
│  │ hash_password()│  │ get_user()      │  │ get_subs()      │  │ get_notifs()    │ │
│  │ create_token() │  │ update_user()   │  │ update_sub()    │  │ mark_read()     │ │
│  └─────────────────┘  └─────────────────┘  └─────────────────┘  └─────────────────┘ │
│                                                                                 │
│  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐ │
│  │   Use Cases     │  │      DTOs      │  │   Unit of Work  │  │   Event Handlers│ │
│  │                 │  │                 │  │                 │  │                 │ │
│  │ UserUseCase     │  │ UserCreateDto   │  │ UnitOfWork      │  │ UserEvents      │ │
│  │ PaymentUseCase  │  │ UserUpdateDto   │  │                 │  │ SubscriptionEvt │ │
│  │                 │  │ SubCreateDto    │  │                 │  │                 │ │
│  └─────────────────┘  └─────────────────┘  └─────────────────┘  └─────────────────┘ │
└─────────────────────────────────────────────────────────────────────────────────┘
                                        │
                                        ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                        🏛️ DOMAIN LAYER (CORE)                                  │
├─────────────────────────────────────────────────────────────────────────────────┤
│  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐ │
│  │   Domain Models│  │   Domain Ports  │  │   Enums        │  │   Exceptions    │ │
│  │                 │  │                 │  │                 │  │                 │ │
│  │ User            │  │ UserRepository  │  │ UserRole        │  │ UserErrors      │ │
│  │ Subscription    │  │ SubRepository   │  │ BillingCycle    │  │ PaymentErrors   │ │
│  │ Payment         │  │ Notification   │  │ PaymentStatus   │  │ SubscriptionErr │ │
│  │ Notification    │  │ PaymentGateway │  │ NotificationType│  │                 │ │
│  └─────────────────┘  └─────────────────┘  └─────────────────┘  └─────────────────┘ │
└─────────────────────────────────────────────────────────────────────────────────┘
                                        │
                                        ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                    🔧 INFRASTRUCTURE LAYER                                     │
├─────────────────────────────────────────────────────────────────────────────────┤
│  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐ │
│  │   Repositories │  │    Adapters     │  │    Clients      │  │   Database      │ │
│  │                 │  │                 │  │                 │  │                 │ │
│  │ SQLAlchemyUser  │  │ Notification    │  │ EmailClient     │  │ MySQL Database  │ │
│  │ SQLAlchemySub   │  │ PaymentGateway  │  │ SMSClient       │  │ Connection Pool │ │
│  │ SQLAlchemyNotif │  │                 │  │ StripeGateway   │  │ Session Mgmt    │ │
│  └─────────────────┘  └─────────────────┘  └─────────────────┘  └─────────────────┘ │
│                                                                                 │
│  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐ │
│  │   Database Models │  │   Auth Providers│  │   Config       │  │   Logging       │ │
│  │                 │  │                 │  │                 │  │                 │ │
│  │ UserModel       │  │ JWTProvider     │  │ Settings        │  │ Logger          │ │
│  │ SubscriptionMod │  │ OAuthProvider   │  │ Database Config │  │ Middleware      │ │
│  │ PaymentModel    │  │                 │  │ CORS Config     │  │                 │ │
│  │ NotificationMod │  │                 │  │                 │  │                 │ │
│  └─────────────────┘  └─────────────────┘  └─────────────────┘  └─────────────────┘ │
└─────────────────────────────────────────────────────────────────────────────────┘
                                        │
                                        ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                        🗄️ DATABASE LAYER                                      │
├─────────────────────────────────────────────────────────────────────────────────┤
│  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐ │
│  │   MySQL Tables  │  │   Relationships│  │   Indexes       │  │   Constraints   │ │
│  │                 │  │                 │  │                 │  │                 │ │
│  │ users           │  │ user → subs     │  │ email_idx       │  │ unique_email    │ │
│  │ subscriptions   │  │ user → payments│  │ user_id_idx     │  │ foreign_keys    │ │
│  │ payments        │  │ sub → payments  │  │ created_at_idx  │  │ not_null        │ │
│  │ notifications   │  │ user → notifs  │  │ status_idx      │  │ check_constraints│ │
│  └─────────────────┘  └─────────────────┘  └─────────────────┘  └─────────────────┘ │
└─────────────────────────────────────────────────────────────────────────────────┘
```

## 🔄 **REQUEST FLOW DIAGRAM**

```
📱 POSTMAN REQUEST
        │
        ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│  🌐 HTTP REQUEST: POST /auth/register                                           │
│  Content-Type: application/json                                                  │
│  Body: {"email": "user@example.com", "password": "password123"}                 │
└─────────────────────────────────────────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│  🔌 FASTAPI APPLICATION                                                        │
│  ├─ CORS Middleware                                                             │
│  ├─ Route Matching: /auth/register                                              │
│  └─ Dependency Injection Resolution                                             │
└─────────────────────────────────────────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│  🎮 AUTH CONTROLLER                                                             │
│  ├─ Parse UserLogin schema                                                      │
│  ├─ Extract email & password                                                    │
│  └─ Call register(email, password, user_service)                               │
└─────────────────────────────────────────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│  🏢 USER SERVICE (Application Layer)                                           │
│  ├─ Create UserCreateDto                                                        │
│  ├─ Check if user exists                                                        │
│  ├─ Hash password (pbkdf2_sha256)                                               │
│  └─ Delegate to repository                                                      │
└─────────────────────────────────────────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│  🏛️ DOMAIN LAYER                                                               │
│  ├─ Create User domain object                                                  │
│  ├─ Set UserRole.BASIC                                                          │
│  ├─ Set is_active=True                                                          │
│  └─ Generate UUID                                                              │
└─────────────────────────────────────────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│  🔧 SQLALCHEMY REPOSITORY (Infrastructure)                                     │
│  ├─ Convert domain to UserModel                                                 │
│  ├─ Add to database session                                                     │
│  ├─ Commit transaction                                                          │
│  └─ Refresh from database                                                      │
└─────────────────────────────────────────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│  🗄️ MYSQL DATABASE                                                             │
│  ├─ INSERT INTO users                                                          │
│  ├─ Set all fields (id, email, hashed_password, etc.)                          │
│  ├─ Create timestamps                                                          │
│  └─ Return generated ID                                                        │
└─────────────────────────────────────────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│  🔄 RESPONSE FLOW                                                               │
│  ├─ UserModel.to_domain()                                                      │
│  ├─ Return User domain object                                                  │
│  ├─ Controller creates response JSON                                           │
│  └─ HTTP 201 Created response                                                  │
└─────────────────────────────────────────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│  📱 POSTMAN RESPONSE                                                           │
│  Status: 201 Created                                                           │
│  Body: {                                                                       │
│    "message": "User created successfully",                                     │
│    "user_id": "b495b268-403b-4f13-9482-af10ad375296"                          │
│  }                                                                             │
└─────────────────────────────────────────────────────────────────────────────────┘
```

## 🏗️ **HEXAGONAL ARCHITECTURE PRINCIPLES**

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                        🎯 DEPENDENCY INJECTION                                 │
├─────────────────────────────────────────────────────────────────────────────────┤
│  Interface Layer → Application Layer → Domain Layer ← Infrastructure Layer      │
│                                                                                 │
│  Controllers depend on Services                                                 │
│  Services depend on Domain Ports                                                │
│  Infrastructure implements Domain Ports                                         │
│  Domain Layer has NO external dependencies                                      │
└─────────────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────────────┐
│                        🔄 DATA FLOW                                             │
├─────────────────────────────────────────────────────────────────────────────────┤
│  HTTP Request → Controllers → Services → Domain → Repositories → Database       │
│                                                                                 │
│  Database → Repositories → Domain → Services → Controllers → HTTP Response      │
└─────────────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────────────┐
│                        📦 LAYER RESPONSIBILITIES                              │
├─────────────────────────────────────────────────────────────────────────────────┤
│  Interface Layer: HTTP handling, request/response mapping                       │
│  Application Layer: Business orchestration, use cases, DTOs                    │
│  Domain Layer: Core business logic, entities, ports                            │
│  Infrastructure Layer: External concerns, database, APIs                        │
└─────────────────────────────────────────────────────────────────────────────────┘
```

## 🎯 **KEY COMPONENTS SUMMARY**

| **Layer** | **Components** | **Responsibilities** |
|-----------|----------------|----------------------|
| **Interface** | HTTP Routers, Controllers, Schemas | Request handling, validation |
| **Application** | Services, Use Cases, DTOs | Business orchestration |
| **Domain** | Models, Ports, Enums | Core business logic |
| **Infrastructure** | Repositories, Adapters, Clients | External integrations |
| **Database** | MySQL Tables, Models | Data persistence |

## ✅ **ARCHITECTURE BENEFITS**

- **🔒 Testability**: Each layer can be tested independently
- **🔄 Maintainability**: Clear separation of concerns
- **📈 Scalability**: Easy to add new features
- **🛡️ Security**: Proper authentication and authorization
- **🏗️ Flexibility**: Easy to swap implementations
- **📊 Monitoring**: Comprehensive logging and error handling

This system demonstrates **PERFECT Hexagonal Architecture** with complete separation of concerns and proper dependency inversion! 🏆✨
