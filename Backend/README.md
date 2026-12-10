# DocItHealth Backend (FastAPI + JSON Demo Data)

## Quick Start

```powershell
cd Backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8090 --reload
```

- **Swagger API Docs**: http://localhost:8090/docs
- **Health Check**: http://localhost:8090/health

## Demo Credentials
- **Admin**: `admin` / `admin123`
- **Doctor**: `doctor` / `doc123`

## Demo Data Folder
All JSON files live in `Backend/demo-data/` and can be edited directly without restarting the server. See the root [README.md](../README.md) for the complete live demo playbook.
