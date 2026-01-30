# Job Application Tracker API (Django REST Framework)

A production-style backend project built using Django REST Framework with service-layer architecture, JWT authentication, pagination, throttling, analytics, and pytest testing.

---

## 🚀 Features

- JWT Authentication (SimpleJWT)
- Clean Service Layer Architecture
- Job Application CRUD with business rule (max 10 active applications per user)
- Dashboard Analytics APIs using ORM aggregations
- Pagination & Rate Limiting (Throttling)
- Owner/Admin Permissions
- Fully tested with Pytest

---

## 🧱 Architecture

View → Service → Model

- apps/ → business domains
- core/ → shared infrastructure (permissions, pagination, throttling)
- config/ → project configuration

---

## 📌 Business Rules

- A user can have *maximum 10 active job applications*
- Only owner or admin can modify applications

---

## 📊 Dashboard Analytics

- Applications by status
- Active vs Closed summary
- Applications per day

---

## 🔐 Authentication
