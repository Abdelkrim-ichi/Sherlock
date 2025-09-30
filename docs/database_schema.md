# Database Schema Documentation

## Subscription Sherlock - Database Schema

### Overview
This document describes the database schema for the Subscription Sherlock application, a SaaS subscription management system.

### Entity Relationship Diagram

```
┌─────────────────┐    ┌──────────────────────┐    ┌─────────────────┐
│      User       │    │    Subscription      │    │     Payment     │
├─────────────────┤    ├──────────────────────┤    ├─────────────────┤
│ id (UUID, PK)   │◄───┤ id (UUID, PK)         │    │ id (UUID, PK)   │
│ email (VARCHAR) │    │ user_id (UUID, FK)    │◄───┤ user_id (UUID)  │
│ hashed_password │    │ name (VARCHAR)        │    │ subscription_id │
│ first_name      │    │ amount (DECIMAL)      │    │ amount (DECIMAL)│
│ last_name       │    │ currency (VARCHAR)    │    │ currency (VARCHAR)│
│ role (ENUM)     │    │ billing_cycle (ENUM)  │    │ status (ENUM)   │
│ is_active       │    │ start_date (DATE)     │    │ method (ENUM)   │
│ created_at      │    │ renewal_date (DATE)  │    │ transaction_id  │
│ updated_at      │    │ category (VARCHAR)    │    │ created_at      │
└─────────────────┘    │ notes (TEXT)         │    │ processed_at    │
                       │ is_active (BOOLEAN)   │    └─────────────────┘
                       │ created_at (TIMESTAMP)│
                       │ updated_at (TIMESTAMP)│
                       └──────────────────────┘
                                │
                                ▼
                       ┌─────────────────┐
                       │  Notification   │
                       ├─────────────────┤
                       │ id (UUID, PK)   │
                       │ user_id (UUID)  │
                       │ type (ENUM)     │
                       │ content (TEXT)  │
                       │ status (ENUM)   │
                       │ created_at      │
                       │ sent_at         │
                       └─────────────────┘
```

### Table Definitions

#### 1. Users Table
```sql
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) UNIQUE NOT NULL,
    hashed_password VARCHAR(255) NOT NULL,
    first_name VARCHAR(100),
    last_name VARCHAR(100),
    role VARCHAR(20) DEFAULT 'basic' CHECK (role IN ('basic', 'premium', 'admin')),
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_role ON users(role);
```

#### 2. Subscriptions Table
```sql
CREATE TABLE subscriptions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    name VARCHAR(255) NOT NULL,
    amount DECIMAL(10,2) NOT NULL,
    currency VARCHAR(3) DEFAULT 'EUR',
    billing_cycle VARCHAR(20) NOT NULL CHECK (billing_cycle IN ('monthly', 'quarterly', 'yearly')),
    start_date DATE NOT NULL,
    renewal_date DATE NOT NULL,
    category VARCHAR(100),
    notes TEXT,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_subscriptions_user_id ON subscriptions(user_id);
CREATE INDEX idx_subscriptions_renewal_date ON subscriptions(renewal_date);
CREATE INDEX idx_subscriptions_is_active ON subscriptions(is_active);
```

#### 3. Payments Table
```sql
CREATE TABLE payments (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    subscription_id UUID NOT NULL REFERENCES subscriptions(id) ON DELETE CASCADE,
    amount DECIMAL(10,2) NOT NULL,
    currency VARCHAR(3) NOT NULL,
    status VARCHAR(20) NOT NULL CHECK (status IN ('pending', 'completed', 'failed', 'refunded')),
    method VARCHAR(20) NOT NULL CHECK (method IN ('credit_card', 'paypal', 'bank_transfer')),
    transaction_id VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    processed_at TIMESTAMP
);

CREATE INDEX idx_payments_user_id ON payments(user_id);
CREATE INDEX idx_payments_subscription_id ON payments(subscription_id);
CREATE INDEX idx_payments_status ON payments(status);
CREATE INDEX idx_payments_created_at ON payments(created_at);
```

#### 4. Notifications Table
```sql
CREATE TABLE notifications (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    type VARCHAR(20) NOT NULL CHECK (type IN ('email', 'sms', 'push')),
    content TEXT NOT NULL,
    status VARCHAR(20) DEFAULT 'pending' CHECK (status IN ('pending', 'sent', 'failed')),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    sent_at TIMESTAMP
);

CREATE INDEX idx_notifications_user_id ON notifications(user_id);
CREATE INDEX idx_notifications_status ON notifications(status);
CREATE INDEX idx_notifications_created_at ON notifications(created_at);
```

### Enums

#### UserRole
- `basic`: Standard user
- `premium`: Premium user with additional features
- `admin`: Administrator

#### BillingCycle
- `monthly`: Monthly billing
- `quarterly`: Quarterly billing (3 months)
- `yearly`: Annual billing

#### PaymentStatus
- `pending`: Payment initiated but not completed
- `completed`: Payment successfully processed
- `failed`: Payment failed
- `refunded`: Payment was refunded

#### PaymentMethod
- `credit_card`: Credit card payment
- `paypal`: PayPal payment
- `bank_transfer`: Bank transfer

#### NotificationType
- `email`: Email notification
- `sms`: SMS notification
- `push`: Push notification

#### NotificationStatus
- `pending`: Notification queued
- `sent`: Notification delivered
- `failed`: Notification failed to send

### Relationships

1. **User → Subscriptions**: One-to-Many
   - A user can have multiple subscriptions
   - When a user is deleted, all their subscriptions are deleted

2. **User → Payments**: One-to-Many
   - A user can have multiple payments
   - When a user is deleted, all their payments are deleted

3. **User → Notifications**: One-to-Many
   - A user can have multiple notifications
   - When a user is deleted, all their notifications are deleted

4. **Subscription → Payments**: One-to-Many
   - A subscription can have multiple payments (recurring payments)
   - When a subscription is deleted, all related payments are deleted

### Indexes

The schema includes the following indexes for optimal performance:

- **Users**: Email (unique), role
- **Subscriptions**: User ID, renewal date, active status
- **Payments**: User ID, subscription ID, status, creation date
- **Notifications**: User ID, status, creation date

### Data Types

- **UUID**: Used for all primary keys and foreign keys
- **VARCHAR**: Variable-length strings for names, emails, etc.
- **DECIMAL(10,2)**: Monetary amounts with 2 decimal places
- **DATE**: Date fields for subscription dates
- **TIMESTAMP**: Automatic timestamp fields
- **TEXT**: Long text fields for notes and content
- **BOOLEAN**: True/false flags
- **ENUM**: Restricted string values for status fields

### Constraints

- **NOT NULL**: Required fields that cannot be empty
- **UNIQUE**: Email addresses must be unique
- **CHECK**: Enum-like constraints for status fields
- **FOREIGN KEY**: Referential integrity between tables
- **CASCADE DELETE**: Automatic cleanup when parent records are deleted
