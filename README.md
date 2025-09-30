# 🕵️‍♂️ Subscription Sherlock

**SaaS de gestion d'abonnements** - A comprehensive subscription management platform built with FastAPI and Clean Architecture.

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Setup Database
- Install MySQL
- Create database: `subscription_sherlock`
- Update `env.example` with your database credentials

### 3. Run Application
```bash
python main.py
```

### 4. Access API
- **API Documentation**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

## 📁 Project Structure

```
correctedapp/
├── api/                    # API dependencies and DI
├── application/           # Application layer (services, use cases)
├── config/                # Configuration and settings
├── domain/                # Domain layer (models, ports, exceptions)
├── infrastructure/        # Infrastructure layer (database, external services)
├── interfaces/           # Interface layer (HTTP controllers, routers)
├── tests/                # Test suite
├── docs/                 # Documentation and utilities
├── main.py               # Application entry point
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## 🎯 Features

- **User Management**: Registration, authentication, profiles
- **Subscription Tracking**: Create, manage, and monitor subscriptions
- **Payment Processing**: Track payments and transactions
- **Notifications**: Automated reminder system
- **Clean Architecture**: Maintainable and testable codebase

## 📚 Documentation

All documentation and utilities are in the `docs/` folder:

- **API Documentation**: `docs/API_ENDPOINTS.md`
- **Setup Guides**: `docs/MYSQL_SETUP.md`, `docs/START_APPLICATION.md`
- **Test Results**: `docs/TEST_RESULTS_FINAL.md`
- **Project Overview**: `docs/project_overview.md`

## 🔧 Development

### Run Tests
```bash
python docs/run_tests.py
```

### Database Operations
```bash
python docs/create_tables.py
python docs/check_database_tables.py
```

### Test Database Connection
```bash
python docs/test_mysql_connection.py
```

## 🎉 Ready to Use!

Your Subscription Sherlock application is fully functional with:
- ✅ **Database**: MySQL configured and migrated
- ✅ **API**: All endpoints working
- ✅ **Authentication**: JWT-based security
- ✅ **Testing**: Complete test suite
- ✅ **Documentation**: Comprehensive guides

**Start your application and access `http://localhost:8000/docs` to explore the API!** 🕵️‍♂️✨