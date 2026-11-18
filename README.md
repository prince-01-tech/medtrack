# Medtrack — Private Medication Adherence Platform

**Medtrack** is an adherence, medication management, and clinical follow-up platform tailored for West Africa and global use. It combines a Flutter mobile app with a FastAPI backend and a Next.js clinical provider portal.

---

## 🏗️ Architecture

```
medtrack/
├── mobile/       # Flutter 3.x Mobile App (Android/iOS)
├── backend/      # FastAPI Python 3.12 Backend + SQLAlchemy ORM
├── admin/        # Next.js 16 + React 19 Clinical Provider Portal
├── docker-compose.yml  # Local Postgres + Backend stack
└── README.md
```

---

## 📱 1. Mobile App (Flutter)

### Features Implemented:
- **Design System:** Midnight Navy (`#0B1B33`), Champagne Gold (`#C9A66B`), Calm Emerald (`#2E8B73`), and Warm Ivory (`#FAF7F2`) with 8pt spatial grid.
- **Onboarding Flow:**
  - Splash screen with brand animation
  - Language selection (English, French, Cameroonian Pidgin)
  - Welcome carousel (4 slides)
  - Phone sign up with Cameroon (+237) phone support
  - 6-digit OTP verification (Demo code: `123456`)
  - Role selection (Patient, Caregiver, Healthcare Provider)
  - Profile setup, daily rhythm timing, and health conditions
  - Notification permissions, reminder styles, and security setup
- **Core Operations:**
  - **Today / Home Screen:** Adherence ring, hero dose card, dose timeline, swipe-to-log actions
  - **Medications Screen:** Drug directory, detailed medication view, add medication form
  - **History Screen:** Interactive calendar with day-by-day dose status
  - **Insights Screen:** Weekly and monthly adherence trends and statistics
  - **Profile & Settings:** Security settings, dark/light theme toggle, caregivers
- **Network Integration:**
  - Native `ApiService` using `Dio` with token interception connecting to the FastAPI backend.

### Run Mobile App:
```powershell
cd mobile
flutter pub get
flutter test
flutter run
```

---

## ⚡ 2. Backend (FastAPI + SQLAlchemy)

### Endpoints:
- `POST /api/v1/auth/otp/send` — Request OTP SMS / Call
- `POST /api/v1/auth/otp/verify` — Verify OTP & generate JWT bearer token (Sandbox code: `123456`)
- `GET /api/v1/drugs/search?q={query}` — Search NIH RxNorm open database (free API)
- `GET /api/v1/medications/` & `POST /api/v1/medications/` — CRUD medication inventory & schedules
- `GET /api/v1/doses/today` — List today's dose schedule and status
- `POST /api/v1/doses/{id}/action` — Log dose as taken / skipped / missed
- `GET /api/v1/inventory/` — Track remaining stock and refill thresholds
- `POST /api/v1/ai/chat` — Healthcare companion assistant with clinical disclaimers

### Run Backend Locally:
```powershell
cd backend
.\.venv\Scripts\activate
uvicorn app.main:app --reload --port 8000
```
- Swagger Interactive Documentation: `http://localhost:8000/docs`
- Health check: `http://localhost:8000/health`

---

## 🌐 3. Clinical & Admin Portal (Next.js)

### Features:
- Cohort adherence tracking (Good, Needs Attention, Critical)
- Real-time dose metrics and missed dose alerts
- Broadcast automated phone calls (IVR) and SMS reminders
- Support for English, French, and Cameroonian Pidgin voice audio

### Run Admin Portal:
```bash
cd admin
npm install
npm run dev
```
Visit `http://localhost:3000` to access the portal.

---

## 🐳 4. Docker Quickstart (PostgreSQL + Backend)

To launch the Postgres database and FastAPI container together:
```bash
docker compose up -d
```
The database will be initialized on port `5432` and the API available at `http://localhost:8000`.

---

## 🔒 100% Free & Open-Source Stack
- Mobile: Flutter, Google Fonts, Riverpod, GoRouter, FL Chart
- Backend: FastAPI, SQLAlchemy, SQLite/PostgreSQL, NIH RxNorm Drug API
- Web: Next.js, React, Tailwind CSS

