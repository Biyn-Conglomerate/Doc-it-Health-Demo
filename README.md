# DocItHealth — Hospital Management System (HMS)

**DocItHealth** is a full-stack Hospital Management System designed to streamline clinical, administrative, and financial operations across outpatient (OPD), inpatient (IPD), appointments, electronic medical records (EMR), billing, master configuration, and reporting workflows.

This repository includes:
- **`Frontend/`** — React 18 + Material UI + Tailwind CSS + Redux Toolkit + React Query application (Webpack 5).
- **`Backend/`** — Modular Python **FastAPI** backend powered by human-editable JSON demo datasets in `Backend/demo-data/` (zero database setup required for demos, designed for easy migration to PostgreSQL/MySQL/SQLite).

---

## Table of Contents

1. [Architecture Overview](#architecture-overview)
2. [Tech Stack](#tech-stack)
3. [Project Structure](#project-structure)
4. [Quick Start (Local Setup)](#quick-start-local-setup)
5. [Demo Credentials](#demo-credentials)
6. [Live Demo Playbook (Step-by-Step Guide)](#live-demo-playbook-step-by-step-guide)
7. [Demo Data Reference](#demo-data-reference)
8. [API Overview](#api-overview)
9. [Troubleshooting](#troubleshooting)
10. [Roadmap](#roadmap)

---

## Architecture Overview

```mermaid
flowchart LR
    Browser["Browser (http://localhost:7070)"] --> FE["DocItHealth Frontend (React 18 + Webpack 5)"]
    FE -->|"REST API (Axios)"| API["DocItHealth FastAPI Backend (http://localhost:8090)"]
    API --> R1["/api/user-service (Auth, Roles, Menu, Dashboard)"]
    API --> R2["/masters (Organization, Area, Clinical, Billing, OT, LIMS)"]
    API --> R3["/opd (Patients, Visits, Appointments, EMR)"]
    API --> R4["/ipd (Beds, Admissions, IPD Charges)"]
    API --> R5["/billing (OPD/IPD Billing, Settlement, Advance, Refund)"]
    API --> R6["/reports (Dynamic Reports & Filters)"]
    R1 & R2 & R3 & R4 & R5 & R6 --> DS["Backend/demo-data/*.json"]
```

All frontend modules communicate with a single unified FastAPI server on `http://localhost:8090`, organized by microservice-style route prefixes.

---

## Tech Stack

| Layer | Technologies |
|---|---|
| **Frontend** | React 18, Webpack 5 (Module Federation), Babel, Material UI (MUI v5), Tailwind CSS, Redux Toolkit, TanStack React Query, React Hook Form + Yup, Recharts, Axios |
| **Backend** | Python 3.13+, FastAPI, Uvicorn, Pydantic |
| **Demo Storage** | File-backed JSON store (`Backend/demo-data/`) with live read/write persistence |

---

## Project Structure

```text
.
├── README.md                  # Project & Demo Documentation (this file)
├── Backend/
│   ├── README.md              # Backend quick start
│   ├── requirements.txt       # Python dependencies (fastapi, uvicorn)
│   ├── app/
│   │   ├── main.py            # FastAPI entrypoint, CORS, router registration
│   │   ├── data_store.py      # JSON load/save helper for demo-data/
│   │   └── routers/
│   │       ├── user_service.py    # Login, logout, drawer menu, icons, dashboard, users, roles
│   │       ├── masters.py         # Core dropdowns, date/age calc, pincode, EMR & billing lookups
│   │       ├── masters_crud.py    # Organization CRUD (Org, Unit, Dept, SubDept, Block, Floor, Employees)
│   │       ├── masters_generic.py # Dynamic CRUD covering 50+ Master collections (/masters, /lims)
│   │       ├── opd.py             # Patients, visits, appointments, OPD EMR
│   │       ├── ipd.py             # Beds, admissions, nurses, IPD billing charges
│   │       ├── billing.py         # OPD/IPD billing, settlement, advance, refunds
│   │       └── reports.py         # Metadata-driven report filters & datasets
│   └── demo-data/
│       ├── users.json                 # Login accounts & user management records
│       ├── sidebar_menu.json          # Dynamic navigation menu & routes
│       ├── dashboard.json             # Dashboard KPIs, charts, doctor status, satisfaction
│       ├── masters.json               # Dropdowns (prefixes, genders, address hierarchy, doctors)
│       ├── masters_org.json           # Organizations, units, departments, blocks, floors
│       ├── masters_all.json           # 53 Master collections (Area, Clinical, Billing, OT, LIMS, etc.)
│       ├── patients.json              # Registered patients
│       ├── visits.json                # OPD visits
│       ├── appointments.json          # Booked appointments
│       ├── emr.json                   # Vitals history, clinical assessments, EMR masters
│       ├── ipd.json                   # Hospital beds, IPD admissions, nurses
│       ├── billing.json               # OPD/IPD bills, services catalog, settlements, refunds
│       ├── role_functionalities.json  # Role-to-module permission matrix
│       └── reports.json               # Report filter schemas & datasets
└── Frontend/
    ├── package.json
    ├── .npmrc                 # legacy-peer-deps=true for React 18 compatibility
    ├── .babelrc               # Babel presets for JSX & modern JS
    ├── webpack.config.js      # Dev server on port 7070
    └── src/                   # React modules (DashBoard, OPD, IPD, Billing, master, Reports, LIMS, etc.)
```

---

## Quick Start (Local Setup)

### Prerequisites
- **Node.js** (v16+ / v18+) and **npm**
- **Python** (v3.10+ / v3.13)

### 1. Start the Backend (Terminal 1)

```powershell
cd Backend
# Optional: create and activate a virtual environment
# python -m venv .venv
# .\.venv\Scripts\Activate.ps1

pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8090 --reload
```

- **Health Check**: `http://localhost:8090/health`
- **Interactive API Docs (Swagger UI)**: `http://localhost:8090/docs`

### 2. Start the Frontend (Terminal 2)

```powershell
cd Frontend
npm install
npm start
```

- **App URL**: `http://localhost:7070`

---

## Demo Credentials

| Role | Username | Password | What to Highlight |
|---|---|---|---|
| **Admin** | `admin` | `admin123` | Full Dashboard (including Earnings card), Billing, Masters, User Management, Reports |
| **Doctor** | `doctor` | `doc123` | Clinical Dashboard (New Patients card) + **Full Doctor OPD EMR** (Diagnosis, Investigations, Services, Prescriptions) |

> **Note**: Leave the 8 **Passcode** boxes blank on the login screen—they are UI-only placeholders.

---

## Live Demo Playbook (Step-by-Step Guide)

Use this walkthrough as your live reference when demonstrating **DocItHealth**.

### 1. Login & Executive Dashboard (`/`)
- **Action**: Log in as `admin` / `admin123`.
- **Talking Points**:
  - **KPI Cards**: Appointments (`42`), Operations (`8`), Patient Queue (`11`), Earnings.
  - **Patient Survey Area Chart**: 6-month trend comparing *New Patients* vs. *Old Patients*.
  - **Patient Satisfaction Pie Chart**: Breakdown across *Excellent*, *Good*, *Average*, *Poor*.
  - **Doctor Status List**: Live availability indicators (*Available* / *Absent*) across specialties.
  - **Booked Appointments Table**: Today's scheduled appointments with quick link to **View All**.
  - **Global Search Bar** (top header): Search **`Rohan`** or **`UHID-1001`** to jump to patient records.

---

### 2. OPD & Patient Care

#### A. Patient Registration (`/opd/patientregistrationform`)
- **Action**: Open **OPD → Patient Registration**.
- **Demo Flow**:
  1. Select **Prefix**, **Gender**, **Blood Group**, **Nationality**, and **ID Proof** (all loaded from `/masters`).
  2. Enter a **DOB** (auto-calculates Age) or enter **Age** (auto-calculates DOB).
  3. Search Pincode **`411001`** (Pune), **`400001`** (Mumbai), **`560001`** (Bengaluru), or **`682001`** (Kochi) to auto-populate City, Taluka, District, State, and Country.
  4. Submit to persist a new patient directly into `Backend/demo-data/patients.json`.

#### B. Patient List (`/opd/patientlist`) & Visit List (`/opd/visitlist`)
- **Demo Patients**:
  - `UHID-1001` — **Rohan Deshmukh** (Male, 34 Y, `9876543210`)
  - `UHID-1002` — **Ananya Iyer** (Female, 28 Y, `9822334455`)
  - `UHID-1003` — **Karan Malhotra** (Male, 9 Y, `9811223344`)
  - `UHID-1004` — **Sneha Joshi** (Female, 41 Y, `9765432109`)
  - `UHID-1005` — **Arjun Nair** (Male, 52 Y, `9900112233`)
- **Action**: Search by name/UHID/mobile, view or edit a patient, and check **Visit List** statuses (*Confirmed*, *Ongoing*, *Completed*).

#### C. OPD EMR (`/opd/emr`)
- **Important Demo Tip**: Log out and log in as **`doctor` / `doc123`** before demoing EMR so the full doctor clinical panels (**Diagnosis**, **Investigations**, **Services**, **Prescription**) are visible.
- **What's Pre-loaded**:
  - Patient banner + vitals trend chart (3 historical visits).
  - Autocomplete search for **Complaints** (`Fever`, `Chest Pain`), **ICD Codes** (`J06.9`, `I10`), **Allergies** (`Penicillin`, `Dust`), **Drugs** (`Paracetamol`, `Amoxicillin`), **Dose**, **Frequency**, **Route**, and **Instructions**.
  - Saving EMR persists the clinical assessment into `Backend/demo-data/emr.json`.

---

### 3. Appointments

#### A. Appointment List (`/appointment/appointmentlist`)
- Shows 5 scheduled appointments with search, **Reschedule**, and **Cancel** actions.

#### B. Book Appointment (`/appointment/bookappointment`)
- **Demo Flow**:
  1. Search an existing patient by mobile (e.g., `9876543210`) or enter a new patient.
  2. Pick Unit → Department (**Cardiology**) → Doctor (**Dr. Aisha Sharma**).
  3. Select a date to load **8 live time slots** (`09:00 AM`–`03:00 PM`, with `10:00 AM` marked Booked).
  4. Submit to book and persist into `appointments.json`.

---

### 4. IPD & Bed Management

#### A. Bed Allocation (`/ipd/bedallocation`)
- **Toggle between Image View and List View** to show 9 hospital beds across 4 wards:
  - **ICU Ward**: `ICU-101` *(Occupied — Arjun Nair)*, `ICU-102` *(Available)*
  - **General Ward A**: `GEN-201` *(Occupied — Rohan Deshmukh)*, `GEN-202`, `GEN-203` *(Available)*
  - **Semi-Private Ward**: `SEMI-301` *(Occupied — Sneha Joshi)*, `SEMI-302` *(Available)*
  - **Private Suites**: `PVT-401`, `PVT-402` *(Available)*
- Click any **green (Available)** bed to trigger the bed allocation confirmation and jump to **Admission Form**.

#### B. Admission List (`/ipd/admissionlist`)
- Displays 3 active IPD admissions (`IPD-2026-001` through `IPD-2026-003`) with ward, bed, doctor, and category details.

---

### 5. Billing & Revenue Cycle

#### A. OPD Billing (`/billing/opd`)
- **Search**: **`Rohan`** / **`UHID-1001`** / **`9876543210`**
  - Loads 2 services (*Cardiology Consultation ₹800* + *12-Lead ECG ₹500*), 1 paid bill (`BILL-2026-001`), and `₹1,500` advance balance.
- **Search**: **`Ananya`** / **`UHID-1002`**
  - Loads *Orthopedics Consultation ₹700* (10% discount) and partial bill `BILL-2026-002` (`₹330` balance).
- **Search**: **`Karan`** / **`UHID-1003`**
  - Clean slate to add services (e.g., search `ECG` or `CBC`) and generate a brand-new bill.

#### B. IPD Billing (`/billing/ipd`)
- **Search**: **`Arjun`** / **`IPD-2026-001`** / **`UHID-1005`**
  - Loads ICU admission (`ICU-101`) with 3 itemized charges:
    - *ICU Bed Charges (3 Days)* — Company (`₹13,500`)
    - *12-Lead ECG & Cardiac Monitoring* — Patient (`₹1,500`)
    - *Cardiac Care Package* — Package (`₹7,500`)
  - Demo the radio filters (**Show All**, **Patient Charges**, **Company Charges**, **Package Charges**).

#### C. Bill Settlement (`/billing/billsettlement`)
- **Self Settlement**: Search **`Rohan`** or **`Ananya`** and click Search to view pending Self bills (`₹500` and `₹330` outstanding).
- **Company Settlement**: Switch to **Company** + **IPD**, select **`Star Health Insurance`** (`₹8,500`) or **`Biyn Technologies`** (`₹1,500`), check bills, and settle.

#### D. Patient Advance (`/billing/patientadvance`)
- **Search**: **`Rohan`** (`₹1,500` advance history) or **`Ananya`** (`₹500` advance history) and record a new advance deposit (Cash, Card, UPI, Insurance).

#### E. Refunds (`/billing/refund`)
- Pre-loaded with 3 sample refunds (`REF-2026-001` ₹500, `REF-2026-002` ₹300, `REF-2026-003` ₹1,500) with search, add, edit, and delete support.

---

### 6. Masters & Administration

All 9 Master categories are accessible from the **Masters** sidebar menu with full CRUD:
- **Organization**: Organizations, Units, Departments, Sub Departments, Cabins, Blocks, Floors, Wards, Rooms, Beds
- **Area**: Countries, States, Districts, Talukas, Cities, Pincodes, Areas
- **General & Referral**: Genders, Citizen ID Proofs, Patient Category, Refer Type/By, Appointment Types/Sources, Discharge Types, Drugs
- **OPD Masters**: Complaints, Symptoms, Allergies, ICD Codes, Vitals, Dose Frequency, Instructions, Routes, Doctor Advice
- **Billing Masters**: Services, Tariffs, Classes, Groups, Sub Groups, Discounts
- **User Management**:
  - **Employee List** (`/masters/usermanagement/employee`): 4 demo employees (*Dr. Aisha Sharma*, *Dr. Vikram Patel*, *Sunita Patil*, *David Ninan*)
  - **Users** (`/masters/usermanagement/employees/users`): Lists `admin` and `doctor` with role/unit/department tags; newly created users can log in immediately
  - **Assign Functionalities** (`/masters/usermanagement/assignfunctionalities`): Pick any role (**Admin**, **Doctor**, **Nurse**, **Billing**) to view and update module/screen permissions
- **Scheduling**, **Operation Theater**, & **LIMS Masters** (Pathology & Radiology)

---

### 7. Dynamic Reports

Open **Reports** in the sidebar:
- **OPD Reports** (`/reports/opd`) — Filter by Date & Department
- **Appointment Reports** (`/reports/appointments`) — Filter by Date & Department
- **Revenue Reports** (`/reports/transactionRevenue`) — Filter by Date & Payment Mode (*Cash*, *UPI*, *Card*, *Insurance*)

---

## Demo Data Reference

All demo data is stored as plain JSON in `Backend/demo-data/`. You can edit any file directly and changes take effect on the next API call—no server restart required.

| File | Purpose |
|---|---|
| `users.json` | Login accounts (`admin`, `doctor`) and User Management records |
| `sidebar_menu.json` | Sidebar navigation tree and route mapping |
| `dashboard.json` | KPI card counts, patient survey series, doctor statuses, satisfaction ratings |
| `masters.json` | Core dropdowns (prefixes, genders, address hierarchy, units, departments, doctors) |
| `masters_org.json` | Organization Master CRUD records (Orgs, Units, Depts, SubDepts, Blocks, Floors) |
| `masters_all.json` | 53 Master collections (Area, Clinical, Billing, OT, LIMS, Employees, Roles, etc.) |
| `patients.json` | Registered OPD patients |
| `visits.json` | OPD visits & queue statuses |
| `appointments.json` | Booked appointments |
| `emr.json` | Vitals history, clinical assessments, and EMR search catalogs |
| `ipd.json` | Hospital beds, IPD admissions, and nurses |
| `billing.json` | OPD/IPD billing patients, service catalog, bills, settlements, advances, refunds |
| `role_functionalities.json` | Role-based permission trees |
| `reports.json` | Metadata-driven report filters and datasets |

To reset your demo state after a presentation, simply restore `Backend/demo-data/` via `git checkout -- Backend/demo-data/`.

---

## API Overview

Full interactive documentation is available at **`http://localhost:8090/docs`** when the backend is running.

| Prefix | Router File | Responsibilities |
|---|---|---|
| `/api/user-service` | `user_service.py` | Login/logout, sidebar menu, SVG icons, dashboard analytics, users, role permissions |
| `/masters` | `masters.py`, `masters_crud.py`, `masters_generic.py` | Dropdowns, date/age calculation, pincode lookup, CRUD for 59 Master collections |
| `/opd` | `opd.py` | Patient registration/list, visit list, appointments, OPD EMR |
| `/ipd` | `ipd.py` | Bed list, admissions, nurse list, IPD charges & admitted patient search |
| `/billing` | `billing.py` | OPD/IPD billing, bill settlement, patient advance, refunds |
| `/lims` | `masters_generic.py` | LIMS Master CRUD (Pathology & Radiology) |
| `/reports` | `reports.py` | Dynamic report filter metadata, report execution, PDF preview stubs |

---

## Troubleshooting

- **Frontend `npm install` peer dependency errors**: Ensure `Frontend/.npmrc` contains `legacy-peer-deps=true` (already included) and run `npm install`.
- **Login succeeded, but Registration screen crashes on `units`**: Log out and log back in so `localStorage.loggedUser` refreshes with the `units` array.
- **Doctor panels missing in OPD EMR**: Log in as **`doctor` / `doc123`** (Admin role hides doctor-only clinical sections).
- **Port conflict**: Frontend runs on `7070` (`Frontend/webpack.config.js`), Backend runs on `8090` (`uvicorn --port 8090`).

---

## Roadmap

- [ ] Replace JSON file store (`data_store.py`) with SQLAlchemy + PostgreSQL / SQLite
- [ ] Add JWT token signing & bcrypt password hashing in `user_service.py`
- [ ] Implement real PDF generation (WeasyPrint / ReportLab) for Bills, Receipts, and Prescriptions
- [ ] Wire up remaining clinical modules: LIMS Work Orders, Pharmacy Counter Sales, Inventory, and HouseKeeping
