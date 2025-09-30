# 🗄️ MySQL Database Setup for Subscription Sherlock

## ✅ **Database Configuration Updated**

Your Subscription Sherlock application has been configured to use **MySQL** instead of PostgreSQL.

## 🔧 **MySQL Setup Instructions**

### **1. Install MySQL**

#### **Option A: Download MySQL Server**
1. **Download MySQL**: Go to https://dev.mysql.com/downloads/mysql/
2. **Choose**: MySQL Community Server
3. **Select**: Windows (x86, 64-bit)
4. **Download**: MySQL Installer for Windows

#### **Option B: Use XAMPP (Easier)**
1. **Download XAMPP**: https://www.apachefriends.org/download.html
2. **Install XAMPP**: Includes MySQL, Apache, PHP
3. **Start MySQL**: Use XAMPP Control Panel

### **2. Create Database**

#### **Using MySQL Command Line:**
```sql
-- Connect to MySQL (root user, no password)
mysql -u root

-- Create database
CREATE DATABASE subscription_sherlock;

-- Exit
EXIT;
```

#### **Using phpMyAdmin (if using XAMPP):**
1. **Open**: http://localhost/phpmyadmin
2. **Click**: "New" to create database
3. **Name**: `subscription_sherlock`
4. **Collation**: `utf8mb4_unicode_ci`
5. **Click**: "Create"

### **3. Update Configuration**

#### **Update your `.env` file:**
```env
# MySQL Configuration (root user, no password)
DATABASE_URL=mysql+pymysql://root@localhost:3306/subscription_sherlock
```

### **4. Install MySQL Dependencies**

```bash
# Install MySQL Python driver
pip install PyMySQL cryptography

# Or install all requirements
pip install -r requirements.txt
```

## 🚀 **Start Your Application**

### **1. Make sure MySQL is running:**
- **XAMPP**: Start MySQL in XAMPP Control Panel
- **MySQL Server**: Start MySQL service in Windows Services

### **2. Start your application:**
```bash
python simple_main.py
```

### **3. Test the connection:**
- **Health Check**: http://localhost:8000/health
- **API Docs**: http://localhost:8000/docs

## 📊 **Database Schema**

Your MySQL database will have these tables:

### **Users Table**
```sql
CREATE TABLE users (
    id CHAR(36) PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    hashed_password VARCHAR(255) NOT NULL,
    first_name VARCHAR(100),
    last_name VARCHAR(100),
    role ENUM('basic', 'premium', 'admin') DEFAULT 'basic',
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);
```

### **Subscriptions Table**
```sql
CREATE TABLE subscriptions (
    id CHAR(36) PRIMARY KEY,
    user_id CHAR(36) NOT NULL,
    name VARCHAR(255) NOT NULL,
    amount DECIMAL(10,2) NOT NULL,
    currency VARCHAR(3) DEFAULT 'EUR',
    billing_cycle ENUM('monthly', 'quarterly', 'yearly') NOT NULL,
    start_date DATE NOT NULL,
    renewal_date DATE NOT NULL,
    category VARCHAR(100),
    notes TEXT,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
```

### **Payments Table**
```sql
CREATE TABLE payments (
    id CHAR(36) PRIMARY KEY,
    user_id CHAR(36) NOT NULL,
    subscription_id CHAR(36) NOT NULL,
    amount DECIMAL(10,2) NOT NULL,
    currency VARCHAR(3) NOT NULL,
    status ENUM('pending', 'completed', 'failed', 'refunded') NOT NULL,
    method ENUM('credit_card', 'paypal', 'bank_transfer') NOT NULL,
    transaction_id VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    processed_at TIMESTAMP NULL,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (subscription_id) REFERENCES subscriptions(id) ON DELETE CASCADE
);
```

### **Notifications Table**
```sql
CREATE TABLE notifications (
    id CHAR(36) PRIMARY KEY,
    user_id CHAR(36) NOT NULL,
    type ENUM('email', 'sms', 'push') NOT NULL,
    content TEXT NOT NULL,
    status ENUM('pending', 'sent', 'failed') DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    sent_at TIMESTAMP NULL,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
```

## 🔧 **Troubleshooting**

### **Connection Issues:**
1. **Check MySQL is running**: `netstat -an | findstr :3306`
2. **Verify credentials**: Make sure username/password are correct
3. **Check database exists**: `SHOW DATABASES;`
4. **Test connection**: `mysql -u root -p -h localhost`

### **Python Connection Issues:**
1. **Install PyMySQL**: `pip install PyMySQL`
2. **Check connection string**: Verify DATABASE_URL format
3. **Test connection**: Run a simple Python script to test

### **Common Errors:**
- **"Access denied"**: Check username/password
- **"Database doesn't exist"**: Create the database first
- **"Can't connect"**: Make sure MySQL is running
- **"Module not found"**: Install PyMySQL

## 🎯 **Next Steps**

1. **✅ Install MySQL** (XAMPP recommended for easy setup)
2. **✅ Create database** `subscription_sherlock`
3. **✅ Update configuration** with your MySQL credentials
4. **✅ Install dependencies** `pip install PyMySQL`
5. **✅ Start application** `python simple_main.py`
6. **✅ Test API** at `http://localhost:8000/docs`

---

**🎉 Your Subscription Sherlock application is now configured for MySQL!** 

Just follow the setup steps above and you'll have a fully functional SaaS application with MySQL database! 🕵️‍♂️✨
