from typing import Any, Dict
from fastapi import APIRouter

from app.data_store import load_json

router = APIRouter(prefix="/reports", tags=["Reports"])


@router.get("/getreportsfilter/{functionality_id}")
def get_reports_filter(functionality_id: str):
    data = load_json("reports.json")
    filters = data.get("filters", {}).get(str(functionality_id)) or data["filters"]["101"]
    return {"statusCode": 200, "result": filters}


@router.post("/{report_name}")
def run_report(report_name: str, payload: Dict[str, Any] = {}):
    data = load_json("reports.json")
    rows = data.get("datasets", {}).get(report_name) or data["datasets"]["opdReport"]

    dept = payload.get("department")
    if isinstance(dept, dict):
        dept = dept.get("label")
    if dept:
        rows = [r for r in rows if r.get("Department", "").lower() == str(dept).lower()]

    pay = payload.get("paymentType")
    if isinstance(pay, dict):
        pay = pay.get("label")
    if pay:
        rows = [r for r in rows if r.get("Payment Mode", "").lower() == str(pay).lower()]

    page = int(payload.get("page", 0))
    size = int(payload.get("size", 10))
    start = page * size
    return {
        "statusCode": 200,
        "count": len(rows),
        "result": rows[start : start + size],
    }


@router.get("/generatePdf/{pdf_type}")
def generate_pdf_stub(pdf_type: str):
    return {
        "statusCode": 200,
        "message": f"Demo PDF preview ({pdf_type})",
        "result": "",
    }
