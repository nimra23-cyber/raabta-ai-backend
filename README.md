# README.md

````md
# RaabtaAI Backend

AI Service Orchestrator Backend for Hackathon Challenge 2  
Built with:
- FastAPI
- Supabase
- Google Antigravity Integration Ready

---

# Features

✅ Provider Discovery API  
✅ Booking Simulation API  
✅ Notification Automation  
✅ Provider Availability Update  
✅ Supabase Database Integration  
✅ RLS Security Policies  
✅ Swagger API Testing  
✅ Agentic Workflow Support

---

# Project Structure

```plaintext
Backend/
│
├── main.py
├── .env
│
├── database/
│   └── supabase_client.py
│
├── routes/
│   ├── providers.py
│   ├── bookings.py
│   └── notifications.py
│
├── requirements.txt
└── README.md
````

---

# Backend Setup

## 1. Clone Repository

```bash
git clone <your-repo-link>
cd Backend
```

---

# 2. Create Virtual Environment

## Windows

```bash
python -m venv venv
```

Activate:

```bash
venv\Scripts\activate
```

---

# 3. Install Dependencies

```bash
pip install fastapi uvicorn supabase python-dotenv
```

OR

```bash
pip install -r requirements.txt
```

---

# 4. Configure Environment Variables

Create `.env` file in root directory.

```env
SUPABASE_URL=your_supabase_url
SUPABASE_KEY=your_supabase_anon_key
```

---

# 5. Run Backend Server

```bash
uvicorn main:app --reload
```

Server will run on:

```plaintext
http://127.0.0.1:8000
```

---

# API Documentation

Swagger Docs:

```plaintext
http://127.0.0.1:8000/docs
```

---

# APIs

## 1. Get Providers

### Endpoint

```http
GET /providers?service_type=AC Technician
```

### Example

```plaintext
http://127.0.0.1:8000/providers?service_type=AC%20Technician
```

---

## 2. Create Booking

### Endpoint

```http
POST /book
```

### Request Body

```json
{
  "provider_name": "Ali AC Services",
  "customer_name": "Ahmed",
  "service_type": "AC Technician",
  "booking_time": "10:00 AM"
}
```

### Workflow

* Booking inserted into database
* Notification automatically created
* Provider availability updated to false

---

## 3. Get Bookings

### Endpoint

```http
GET /bookings
```

---

## 4. Send Notification

### Endpoint

```http
POST /send-notification
```

### Request Body

```json
{
  "customer_name": "Ahmed",
  "message": "Your booking is confirmed"
}
```

---

## 5. Get Notifications

### Endpoint

```http
GET /notifications
```

---

# Database Tables

## providers

| Column       | Type    |
| ------------ | ------- |
| id           | bigint  |
| name         | text    |
| service_type | text    |
| location     | text    |
| rating       | float   |
| distance     | float   |
| available    | boolean |

---

## bookings

| Column        | Type   |
| ------------- | ------ |
| id            | bigint |
| provider_name | text   |
| customer_name | text   |
| service_type  | text   |
| booking_time  | text   |
| status        | text   |

---

## notifications

| Column        | Type   |
| ------------- | ------ |
| id            | bigint |
| customer_name | text   |
| message       | text   |
| status        | text   |

---

# Agentic Workflow

```plaintext
User Request
↓
Provider Matching
↓
Booking Simulation
↓
Notification Trigger
↓
Provider Availability Update
↓
Database State Change
```

---

# Frontend Integration

Frontend team can connect using:

```plaintext
http://127.0.0.1:8000
```

Example:

```javascript
fetch("http://127.0.0.1:8000/providers?service_type=AC Technician")
```

---

# Important Notes

* Supabase RLS policies are enabled
* Use anon public key only
* Backend ready for Antigravity orchestration
* Mobile app/frontend can directly consume APIs

---

# Deployment (Later)

Recommended:

* Google Cloud Run

---

# Team Notes

* Backend APIs completed
* Database connected
* Simulation workflows operational
* Ready for frontend integration
* Ready for Antigravity orchestration

---

# Developed For

Hackathon Challenge 2
AI Service Orchestrator for Informal Economy