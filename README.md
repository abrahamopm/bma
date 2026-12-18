<div align="center">

  <h1 style="font-size: 3rem; font-weight: bold; background: -webkit-linear-gradient(45deg, #6366f1, #ec4899); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">
    Biometric Attendance System
  </h1>

  <h3 style="color: #6b7280; font-family: 'Inter', sans-serif;">
    College of Technology and Built Environment
  </h3>
  
  <p style="font-size: 1.1rem; color: #4b5563;">
    <strong>Advisor:</strong> Ms. Nuniyat Kifle &nbsp;|&nbsp; <strong>Date:</strong> January 2026
  </p>

  <p>
    <a href="#features">Features</a> •
    <a href="#team-members">Team</a> •
    <a href="#tech-stack">Tech Stack</a> •
    <a href="#setup">Setup</a>
  </p>

  <br />

  ![Project Status](https://img.shields.io/badge/Status-Completed-success?style=for-the-badge&logo=activity)
  ![License](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge&logo=scale)
  ![Version](https://img.shields.io/badge/Version-1.0.0-purple?style=for-the-badge&logo=git)

</div>

<br />

---

## 📖 **Project Overview**

The **Biometric Attendance System** is a state-of-the-art solution designed to modernize educational attendance tracking. Developed by **Section 2 students** for the College of Technology and Built Environment, this project leverages **Algorithms and Libraries** to authenticate students via facial recognition, ensuring **100% accuracy** and eliminating proxy attendance.

### 🏆 **Why This Project Stands Out**
*   **Zero Proxy Tolerance**: Utilizes advanced geometric facial mapping to prevent fraudulent attendance.
*   **Paperless Campus**: significantly reduces paper waste, contributing to a greener environment.
*   **Time Efficiency**: Marks attendance for an entire class in a fraction of the time compared to manual roll calls.
*   **Live Analytics**: Provides real-time insights into student attendance patterns for better academic interventions.

---

## 👥 **Team Members**



| No. | Name | ID Number | Role |
| :--- | :--- | :--- | :--- |
| 1. | **Abraham Nigatu** | UGR/7532/16 | *Backend Developer* |
| 2. | **Hermela Teklegebriel** | UGR/5174/16 | *Figma Designer* |
| 3. | **Manuhe Habtamu** | UGR/2808/16 | *Backend Developer* |
| 4. | **Naomi Mesfin** | UGR/8207/16 | *Developer* |
| 5. | **Tsedeniya Fiseha** | UGR/9263/16 | *Frontend Developer* |
| 6. | **Yordanos Teshome** | UGR/0489/16 | *Developer* |
| 7. | **Zenebu Melaku** | UGR/6058/16 | *Figma Designer* |

> **Credit:** Special thanks to **Kaleab "the Gooner" Mulugeta** for the architectural guidance.

---

## 🌟 **Key Features**

*   **🤖 AI-Powered Facial Recognition**: Seamless, contact-less attendance using OpenCV and dlib.
*   **🛡️ Liveness Detection**: (Planned/Pro) Prevents spoofing using photos or videos.
*   **⚡ Real-Time Dashboard**: Instant feedback for students and admins.
*   **📊 Automated Reporting**: Generates weekly/monthly PDF & Excel reports automatically.
*   **🎨 Dynamic UI/UX**: A responsive, dark-mode enabled interface built with React & Framer Motion.
*   **🔐 Role-Based Access Control**: Secure login for Admins, Teachers, and Students.

---

## 🏗️ **System Architecture**

The system follows a modern **Client-Server Architecture**:

1.  **Frontend (Client)**: React.js application captures video feed and handles user interaction.
2.  **API Layer**: RESTful endpoints protected by JWT Authentication transfer data securely.
3.  **Backend (Server)**: Django processes images, runs facial recognition algorithms, and manages the SQLite/PostgreSQL database.
4.  **Database**: Stores user profiles, hashed face encodings, and attendance logs.

---

## 🛠️ **Tech Stack**

<details open>
<summary><strong>🖥️ Frontend</strong></summary>
<br />

| Tech | Description |
| :--- | :--- |
| ![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB) | Dynamic UI Rendering |
| ![Vite](https://img.shields.io/badge/Vite-646CFF?style=for-the-badge&logo=vite&logoColor=white) | Build Tool |
| ![Tailwind](https://img.shields.io/badge/Tailwind-38B2AC?style=for-the-badge&logo=tailwind-css&logoColor=white) | Modern Styling |

</details>

<details open>
<summary><strong>⚙️ Backend</strong></summary>
<br />

| Tech | Description |
| :--- | :--- |
| ![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white) | API & Verification Logic |
| ![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white) | Image Processing |
| ![Pandas](https://img.shields.io/badge/pandas-150458?style=for-the-badge&logo=pandas&logoColor=white) | Data Analysis |

</details>

---

## 🚀 **Getting Started** <a id="setup"></a>

### **Prerequisites**
*   **Node.js** (v18+)
*   **Python** (v3.10+)

📦 Deployment Status
The system has not been deployed to the cloud yet due to the requirement for paid features in cloud services (e.g., hosting, database scaling, and AI model serving). We plan to deploy it soon once we secure the necessary resources or sponsorships for these paid features.

###  Installation

1.  **Clone the Repo**:
    ```bash
    git clone https://github.com/your-username/biometric-attendance-system.git
    cd biometric-attendance-system
    ```

2.  **Backend Setup**:
    ```bash
    cd backend
    python -m venv venv
    # Activate: venv\Scripts\activate (Win) or source venv/bin/activate (Mac/Linux)
    pip install -r requirements.txt
    python manage.py runserver
    ```

3.  **Frontend Setup**:
    ```bash
    cd frontend
    npm install
    npm run dev
    ```

---

## ⚙️ **Configuration & Database (PostgreSQL)**

The backend is configured through environment variables. Copy the template and adjust values:

```bash
cd backend
cp .env.example .env
```

*   `SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS`, `CORS_ALLOWED_ORIGINS`, and `TIME_ZONE` control core Django settings. `ALLOWED_HOSTS` and `CORS_ALLOWED_ORIGINS` accept comma-separated lists.
*   `DATABASE_URL` selects the database:
    *   Leave it empty/unset to use the zero-config local SQLite fallback (`backend/db.sqlite3`).
    *   Set it to a PostgreSQL URL (e.g. `postgres://biometric:biometric@localhost:5432/biometric_attendance`) to use PostgreSQL.
*   Email settings (`EMAIL_*`, `DEFAULT_FROM_EMAIL`) and link settings (`FRONTEND_VERIFY_URL`, `SITE_URL`) are optional for local development; email defaults to the console backend.

### Quick Start with Docker Compose

Requires Docker with the Compose plugin. From `biometric-attendance-system/`:

```bash
docker compose up --build
```

This starts PostgreSQL 16 (`db`) and Django (`backend`) on port `8000`. The backend waits for the database healthcheck, runs migrations automatically (`python manage.py migrate`), and then starts the development server. PostgreSQL data persists in the `pgdata` named volume.

### Manual Local Run (with PostgreSQL)

Start a PostgreSQL server (locally installed or via `docker compose up -d db`), create a `biometric` database/user, set `DATABASE_URL` in `backend/.env`, then:

```bash
cd backend
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

The health check endpoint is available without authentication at `GET /api/health/` and returns `{"status": "ok"}`.

### Frontend Configuration

Copy `frontend/.env.example` to `frontend/.env` and set `VITE_API_BASE_URL` (must include the `/api` prefix):

```bash
cd frontend
cp .env.example .env
# VITE_API_BASE_URL=http://127.0.0.1:8000/api
```

Both `backend/.env` and `frontend/.env` are gitignored; only the `.env.example` templates are tracked.

> **Security note:** For production, always set a strong, unique `SECRET_KEY`, set `DEBUG=False`, configure explicit `ALLOWED_HOSTS` and `CORS_ALLOWED_ORIGINS` (never wildcard origins), use PostgreSQL with a non-default password, and serve the application over HTTPS.

---

## 📸 **Screenshots**

| **Dashboard (Light)** | **Login Page** |
|:---:|:---:|
| <img src="assets/dashboard-light.png" alt="Dashboard Light" width="100%"> | <img src="assets/login.png" alt="Login Page" width="100%"> |

| **Dashboard (Dark)** | **Sidebar Collapsed** |
|:---:|:---:|
| <img src="assets/dashboard-dark.png" alt="Dashboard Dark" width="100%"> | <img src="assets/sidebar-collapsed.png" alt="Sidebar Collapsed" width="100%"> |

---


