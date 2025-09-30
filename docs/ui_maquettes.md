# Subscription Sherlock - UI Mockups & Maquettes

## Application Overview
Subscription Sherlock is a SaaS subscription management application that helps users track, manage, and monitor their various subscriptions.

## Design System

### Color Palette
- **Primary**: #2563EB (Blue)
- **Secondary**: #10B981 (Green)
- **Accent**: #F59E0B (Amber)
- **Danger**: #EF4444 (Red)
- **Neutral**: #6B7280 (Gray)
- **Background**: #F9FAFB (Light Gray)
- **Surface**: #FFFFFF (White)

### Typography
- **Headings**: Inter, 600-700 weight
- **Body**: Inter, 400-500 weight
- **Monospace**: JetBrains Mono (for amounts, dates)

## Page Mockups

### 1. Landing Page / Login
```
┌─────────────────────────────────────────────────────────────┐
│                    Subscription Sherlock                    │
│                     Manage Your Subscriptions              │
│                                                             │
│  ┌─────────────────┐  ┌─────────────────┐                 │
│  │   Email         │  │   Password      │                 │
│  │   ──────────────│  │   ──────────────│                 │
│  └─────────────────┘  └─────────────────┘                 │
│                                                             │
│  ┌─────────────────────────────────────────────────────────┐ │
│  │              Sign In                                    │ │
│  └─────────────────────────────────────────────────────────┘ │
│                                                             │
│  Don't have an account? Sign up                             │
└─────────────────────────────────────────────────────────────┘
```

### 2. Dashboard Overview
```
┌─────────────────────────────────────────────────────────────┐
│ Subscription Sherlock                    👤 John Doe    ⚙️  │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  📊 Dashboard Overview                                      │
│                                                             │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────┐ │
│  │ Total Monthly│ │ Active Subs│ │ Upcoming    │ │ Savings │ │
│  │ €127.50     │ │ 8          │ │ 3           │ │ €45.20  │ │
│  └─────────────┘ └─────────────┘ └─────────────┘ └─────────┘ │
│                                                             │
│  📅 Upcoming Renewals (Next 7 Days)                        │
│  ┌─────────────────────────────────────────────────────────┐ │
│  │ 🎵 Spotify Premium    €9.99    Jan 15, 2024    ⚠️      │ │
│  │ 📺 Netflix Standard   €13.99   Jan 16, 2024    ⚠️      │ │
│  │ ☁️ Adobe Creative     €52.99   Jan 18, 2024    ⚠️      │ │
│  └─────────────────────────────────────────────────────────┘ │
│                                                             │
│  📈 Monthly Spending Trend                                  │
│  ┌─────────────────────────────────────────────────────────┐ │
│  │     Jan  Feb  Mar  Apr  May  Jun                       │ │
│  │ €120 €135 €127 €142 €118 €127                          │ │
│  └─────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
```

### 3. Subscriptions List View
```
┌─────────────────────────────────────────────────────────────┐
│ Subscriptions                    🔍 Search    ➕ Add New    │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  Filters: [All] [Active] [Inactive] [Category ▼] [Sort ▼]   │
│                                                             │
│  ┌─────────────────────────────────────────────────────────┐ │
│  │ 🎵 Spotify Premium                    €9.99/month       │ │
│  │ Monthly • Next: Jan 15, 2024         [Edit] [Pause]    │ │
│  │ Entertainment • Music Streaming                         │ │
│  └─────────────────────────────────────────────────────────┘ │
│                                                             │
│  ┌─────────────────────────────────────────────────────────┐ │
│  │ 📺 Netflix Standard                   €13.99/month      │ │
│  │ Monthly • Next: Jan 16, 2024         [Edit] [Pause]    │ │
│  │ Entertainment • Video Streaming                         │ │
│  └─────────────────────────────────────────────────────────┘ │
│                                                             │
│  ┌─────────────────────────────────────────────────────────┐ │
│  │ ☁️ Adobe Creative Cloud              €52.99/month       │ │
│  │ Monthly • Next: Jan 18, 2024         [Edit] [Pause]    │ │
│  │ Productivity • Design Software                          │ │
│  └─────────────────────────────────────────────────────────┘ │
│                                                             │
│  ┌─────────────────────────────────────────────────────────┐ │
│  │ 💼 Microsoft 365 Business            €5.00/month        │ │
│  │ Monthly • Next: Feb 1, 2024          [Edit] [Pause]    │ │
│  │ Productivity • Office Suite                            │ │
│  └─────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
```

### 4. Add/Edit Subscription Form
```
┌─────────────────────────────────────────────────────────────┐
│ Add New Subscription                                        │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  Service Name *                                             │
│  ┌─────────────────────────────────────────────────────────┐ │
│  │ Netflix Standard                                        │ │
│  └─────────────────────────────────────────────────────────┘ │
│                                                             │
│  Amount *                    Currency *                    │
│  ┌─────────────┐            ┌─────────────┐                │
│  │ 13.99       │            │ EUR ▼       │                │
│  └─────────────┘            └─────────────┘                │
│                                                             │
│  Billing Cycle *                                            │
│  ┌─────────────────────────────────────────────────────────┐ │
│  │ Monthly ▼                                               │ │
│  └─────────────────────────────────────────────────────────┘ │
│                                                             │
│  Start Date *                Next Renewal *                │
│  ┌─────────────┐            ┌─────────────┐                │
│  │ 2024-01-01  │            │ 2024-02-01  │                │
│  └─────────────┘            └─────────────┘                │
│                                                             │
│  Category                                                    │
│  ┌─────────────────────────────────────────────────────────┐ │
│  │ Entertainment ▼                                        │ │
│  └─────────────────────────────────────────────────────────┘ │
│                                                             │
│  Notes                                                       │
│  ┌─────────────────────────────────────────────────────────┐ │
│  │ Family plan with 4 screens                             │ │
│  └─────────────────────────────────────────────────────────┘ │
│                                                             │
│  ┌─────────────┐  ┌─────────────┐                          │
│  │   Cancel    │  │   Save      │                          │
│  └─────────────┘  └─────────────┘                          │
└─────────────────────────────────────────────────────────────┘
```

### 5. Subscription Detail View
```
┌─────────────────────────────────────────────────────────────┐
│ ← Back to Subscriptions                                     │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  🎵 Spotify Premium                                         │
│  €9.99/month • Monthly • Entertainment                      │
│                                                             │
│  ┌─────────────────────────────────────────────────────────┐ │
│  │ 📊 Subscription Details                                 │ │
│  │                                                         │ │
│  │ Amount: €9.99                                           │ │
│  │ Currency: EUR                                           │ │
│  │ Billing Cycle: Monthly                                  │ │
│  │ Start Date: Jan 1, 2024                                │ │
│  │ Next Renewal: Feb 1, 2024                               │ │
│  │ Status: Active                                          │ │
│  │ Category: Entertainment                                 │ │
│  │ Notes: Premium plan with ad-free music                  │ │
│  └─────────────────────────────────────────────────────────┘ │
│                                                             │
│  ┌─────────────────────────────────────────────────────────┐ │
│  │ 💳 Payment History                                      │ │
│  │                                                         │ │
│  │ Jan 1, 2024    €9.99    ✅ Completed                   │ │
│  │ Dec 1, 2023    €9.99    ✅ Completed                   │ │
│  │ Nov 1, 2023    €9.99    ✅ Completed                   │ │
│  └─────────────────────────────────────────────────────────┘ │
│                                                             │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐        │
│  │    Edit     │  │    Pause    │  │   Cancel    │        │
│  └─────────────┘  └─────────────┘  └─────────────┘        │
└─────────────────────────────────────────────────────────────┘
```

### 6. Analytics & Reports
```
┌─────────────────────────────────────────────────────────────┐
│ Analytics & Reports                                         │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  📊 Spending Overview                                       │
│                                                             │
│  ┌─────────────────────────────────────────────────────────┐ │
│  │ Monthly Spending Trend                                 │ │
│  │                                                         │ │
│  │ €150 ┤                                                   │ │
│  │ €120 ┤     ●                                             │ │
│  │ €90  ┤   ●   ●                                           │ │
│  │ €60  ┤ ●       ●                                         │ │
│  │ €30  ┤           ●                                       │ │
│  │ €0   └───────────────────────────────────────────────── │ │
│  │      Jan Feb Mar Apr May Jun                            │ │
│  └─────────────────────────────────────────────────────────┘ │
│                                                             │
│  📈 Category Breakdown                                      │
│  ┌─────────────────────────────────────────────────────────┐ │
│  │ Entertainment     ████████████████████ 45% (€57.50)   │ │
│  │ Productivity      ████████████ 30% (€38.25)           │ │
│  │ Security          ██████ 15% (€19.13)                 │ │
│  │ Other             ████ 10% (€12.75)                   │ │
│  └─────────────────────────────────────────────────────────┘ │
│                                                             │
│  💡 Insights & Recommendations                              │
│  ┌─────────────────────────────────────────────────────────┐ │
│  │ • You could save €15/month by switching to annual      │ │
│  │   billing for Adobe Creative Cloud                    │ │
│  │ • Consider pausing unused subscriptions                │ │
│  │ • Your spending increased 8% this month                │ │
│  └─────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
```

### 7. Settings & Profile
```
┌─────────────────────────────────────────────────────────────┐
│ Settings & Profile                                          │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  👤 Profile Information                                    │
│  ┌─────────────────────────────────────────────────────────┐ │
│  │ First Name: John                                        │ │
│  │ Last Name: Doe                                          │ │
│  │ Email: john.doe@email.com                               │ │
│  │ Password: •••••••••• [Change]                          │ │
│  └─────────────────────────────────────────────────────────┘ │
│                                                             │
│  🔔 Notification Settings                                  │
│  ┌─────────────────────────────────────────────────────────┐ │
│  │ Email Notifications: ☑️                                │ │
│  │ SMS Notifications: ☐                                   │ │
│  │ Push Notifications: ☑️                                 │ │
│  │ Renewal Reminders: 3 days before ☑️                    │ │
│  │ Spending Alerts: When over budget ☑️                   │ │
│  └─────────────────────────────────────────────────────────┘ │
│                                                             │
│  💳 Payment Methods                                         │
│  ┌─────────────────────────────────────────────────────────┐ │
│  │ **** **** **** 1234 (Visa)                             │ │
│  │ Expires: 12/25                    [Edit] [Remove]       │ │
│  │                                                         │ │
│  │ + Add New Payment Method                                │ │
│  └─────────────────────────────────────────────────────────┘ │
│                                                             │
│  ┌─────────────┐  ┌─────────────┐                          │
│  │   Cancel    │  │   Save      │                          │
│  └─────────────┘  └─────────────┘                          │
└─────────────────────────────────────────────────────────────┘
```

### 8. Mobile App Views

#### Mobile Dashboard
```
┌─────────────────┐
│ Subscription    │
│ Sherlock    👤  │
├─────────────────┤
│                 │
│ 💰 €127.50      │
│ This Month      │
│                 │
│ 📊 8 Active     │
│ Subscriptions   │
│                 │
│ ⚠️ 3 Upcoming   │
│ Renewals        │
│                 │
│ ┌─────────────┐ │
│ │ 🎵 Spotify  │ │
│ │ €9.99       │ │
│ │ Jan 15      │ │
│ └─────────────┘ │
│                 │
│ ┌─────────────┐ │
│ │ 📺 Netflix  │ │
│ │ €13.99      │ │
│ │ Jan 16      │ │
│ └─────────────┘ │
│                 │
│ [+ Add New]     │
└─────────────────┘
```

#### Mobile Subscription List
```
┌─────────────────┐
│ ← Subscriptions │
│                 │
│ 🔍 Search       │
│                 │
│ ┌─────────────┐ │
│ │ 🎵 Spotify  │ │
│ │ Premium     │ │
│ │ €9.99/mo    │ │
│ │ Next: Jan 15│ │
│ └─────────────┘ │
│                 │
│ ┌─────────────┐ │
│ │ 📺 Netflix  │ │
│ │ Standard    │ │
│ │ €13.99/mo   │ │
│ │ Next: Jan 16│ │
│ └─────────────┘ │
│                 │
│ ┌─────────────┐ │
│ │ ☁️ Adobe    │ │
│ │ Creative    │ │
│ │ €52.99/mo   │ │
│ │ Next: Jan 18│ │
│ └─────────────┘ │
│                 │
│ [+ Add New]     │
└─────────────────┘
```

## Component Library

### Buttons
```
┌─────────────┐  ┌─────────────┐  ┌─────────────┐
│   Primary   │  │  Secondary  │  │    Danger   │
└─────────────┘  └─────────────┘  └─────────────┘

┌─────────────┐  ┌─────────────┐
│   Outline   │  │    Ghost    │
└─────────────┘  └─────────────┘
```

### Cards
```
┌─────────────────────────────────┐
│ 📊 Monthly Spending             │
│ €127.50                        │
│ +8% from last month            │
└─────────────────────────────────┘
```

### Form Elements
```
┌─────────────────────────────────┐
│ Email Address                   │
│ ─────────────────────────────── │
│                                 │
└─────────────────────────────────┘

┌─────────────────────────────────┐
│ Billing Cycle ▼                 │
│ Monthly                         │
└─────────────────────────────────┘
```

## Responsive Design

### Breakpoints
- **Mobile**: 320px - 768px
- **Tablet**: 768px - 1024px
- **Desktop**: 1024px+

### Mobile-First Approach
- Touch-friendly interface elements
- Swipe gestures for navigation
- Optimized for one-handed use
- Clear visual hierarchy

## Accessibility Features

- High contrast mode support
- Screen reader compatibility
- Keyboard navigation
- Focus indicators
- ARIA labels and descriptions
- Color-blind friendly palette
