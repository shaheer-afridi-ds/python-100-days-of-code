 <div align="center">

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:0D1117,45:0E4C48,100:087E63&height=210&section=header&text=AR%20RAHEEM&fontSize=54&fontColor=FFFFFF&fontAlignY=35&desc=HEALTHCARE%20MANAGEMENT%20SYSTEM&descSize=19&descColor=55DFB3&descAlignY=58&animation=fadeIn"/>

### A Unified Platform for Healthcare Operations

**Patients · Appointments · Diagnostics · Pharmacy · Billing · Finance**

![Python](https://img.shields.io/badge/Python-0D1117?style=for-the-badge&logo=python&logoColor=55DFB3)
![Flask](https://img.shields.io/badge/Flask-0D1117?style=for-the-badge&logo=flask&logoColor=55DFB3)
![MySQL](https://img.shields.io/badge/MySQL-0D1117?style=for-the-badge&logo=mysql&logoColor=55DFB3)
![JavaScript](https://img.shields.io/badge/JavaScript-0D1117?style=for-the-badge&logo=javascript&logoColor=55DFB3)

![Database](https://img.shields.io/badge/Database-MySQL_8-087E63?style=flat-square)
![Tests](https://img.shields.io/badge/Tests-18_Passed-087E63?style=flat-square)

<br/>

[Overview](#-overview) · [Modules](#-system-modules) · [Architecture](#-system-architecture) · [Technology](#-technology-stack) · [Installation](#-installation--setup)

</div>

---

## 📊 The Analytics Experience

<div align="center">

<img src="screenshots/dashboard.webp" width="100%" alt="Ar Raheem Healthcare Management System - Analytics Dashboard"/>

**Centralized healthcare analytics and operational visibility.**

<sub>Dashboard preview featuring patient activity, appointments, revenue, diagnostics, pharmacy sales, and departmental performance. Displayed KPI values are illustrative.</sub>

</div>

---

## 🏥 Overview

**Ar Raheem Healthcare Management System** is an integrated web-based application developed for Ar Raheem Healthcare to manage and streamline its day-to-day clinical and administrative operations.

The system brings multiple healthcare departments together through a centralized platform, connecting patient management, appointment scheduling, clinical visits, laboratory and ultrasound diagnostics, pharmacy inventory, billing, staff salaries, and financial administration.

Designed around real operational workflows, the platform helps organize information, coordinate departmental activities, maintain structured records, and provide visibility into healthcare operations.

This repository contains a copy of the developed system.

---

## ✨ System Modules

| Module | Capabilities |
|---|---|
| 🧑‍⚕️ **Patient Management** | Patient registration, records, and visit management |
| 📅 **Appointments** | Appointment scheduling and clash detection |
| 🧪 **Diagnostics** | Laboratory orders, specimens, ultrasound, and versioned reports |
| 💊 **Pharmacy** | Batch-based inventory, expiry monitoring, low-stock alerts, and sales |
| 💳 **Billing & Payments** | Bill generation, partial payments, and overpayment protection |
| 📊 **Financial Management** | Revenue overview, salaries, and expense tracking |
| 🔐 **Administration** | Eight user roles, permissions, login protection, and audit trail |

---

## ⚙️ System Architecture

The application uses a centralized web architecture, with Flask handling application logic and MySQL managing persistent data.

### Database Architecture

The relational database consists of 24 core business tables, alongside supporting role-management and audit-trail tables.

| Engineering Area | Implementation |
|---|---|
| Referential Integrity | Foreign keys and relational constraints |
| Business Rules | Database-level constraints |
| Transaction Management | Transactional operations and row locking |
| Financial Integrity | Payment validation and overpayment protection |
| Inventory Integrity | Concurrency-aware stock operations |
| Diagnostic Records | Immutable released reports and versioning |
| Access Management | Role-based permissions |
| Accountability | Audit trail |

### Database Documentation

- [Entity Relationship Diagram](docs/ER_DIAGRAM.md)
- [Database Data Dictionary](docs/DATA_DICTIONARY.md)
- [SQL Schema](docs/schema.sql)
- [Role & Permission Matrix](docs/PERMISSIONS.md)
- [Database Setup Guide](docs/SETUP.md)

---

## 🔐 Security & Data Integrity

Security and data consistency are integrated into the application.

- **Role-Based Access Control:** Eight distinct user roles.
- **CSRF Protection:** Protection against cross-site request forgery.
- **Login Lockout:** Protection against repeated failed login attempts.
- **Audit Trail:** Tracking relevant application activities.
- **Database Constraints:** Enforcing business rules.
- **Transaction Safety:** Row locking for critical payment and inventory operations.
- **Report Versioning:** Preserving released diagnostic reports and their correction history.

---

## 🧰 Technology Stack

| Component | Technology |
|---|---|
| Backend | Python |
| Web Framework | Flask |
| Database | MySQL 8 |
| Frontend | JavaScript |
| Testing Database | SQLite |
| Version Control | Git |

---

## 🚀 Installation & Setup

### Prerequisites

- Python 3.11 or 3.12
- MySQL 8.0.16 or later
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/shaheer-afridi-ds/clinic-management-system.git

cd clinic-management-system
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate:

**Windows**
```bash
.venv\Scripts\activate
```

**Linux / macOS**
```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

```bash
copy .env.example .env
```

Configure the required variables:

- `SECRET_KEY`
- `DATABASE_URL`
- `DEMO_PASSWORD`

Never commit actual credentials or your `.env` file.

### 5. Initialize the Database

Create the MySQL database using the instructions in [docs/SETUP.md](docs/SETUP.md).

Apply migrations:

```bash
flask --app app:create_app db upgrade
```

### 6. Seed Initial Data

```bash
flask --app app:create_app seed
```

### 7. Run the Application

```bash
flask --app app:create_app run
```

Open:

`http://127.0.0.1:5000`

Sign in using the administrator account and demo password configured in your environment.

---

## 🧪 Testing

The application includes automated tests covering important application workflows.

| Metric | Result |
|---|---:|
| Passed Tests | 18 |
| Testing Database | SQLite |
| MySQL Concurrency Tests | Require dedicated test database |

Run the test suite:

```bash
pytest
```

---

## 📚 Project Documentation

| Resource | Description |
|---|---|
| [ER Diagram](docs/ER_DIAGRAM.md) | Database entities and relationships |
| [Data Dictionary](docs/DATA_DICTIONARY.md) | Table and field definitions |
| [SQL Schema](docs/schema.sql) | Database structure |
| [Permissions](docs/PERMISSIONS.md) | Roles and access permissions |
| [Setup Guide](docs/SETUP.md) | Installation and configuration |

---

<div align="center">

### AR RAHEEM HEALTHCARE

**Healthcare Management System**

Connecting clinical operations through technology.

<br/>

<sub>Designed & Developed by Shaheer Afridi</sub>

<br/><br/>

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:087E63,50:0E4C48,100:0D1117&height=110&section=footer"/>

</div>
