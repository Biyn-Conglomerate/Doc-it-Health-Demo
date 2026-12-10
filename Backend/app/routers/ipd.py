from datetime import date
from typing import Any, Dict, Optional
from fastapi import APIRouter
from pydantic import BaseModel

from app.data_store import load_json, save_json

router = APIRouter(prefix="/ipd", tags=["IPD"])


class IpdListRequest(BaseModel):
    page: int = 0
    size: int = 10
    searchString: str = ""
    unitId: Optional[int] = None
    floorId: Optional[int] = None


@router.get("/beds/list")
def get_beds_list():
    ipd = load_json("ipd.json")
    return {"statusCode": 200, "result": ipd.get("beds", [])}


@router.post("/admission/admissionList")
def get_admission_list(payload: IpdListRequest):
    ipd = load_json("ipd.json")
    admissions = ipd.get("admissions", [])
    q = (payload.searchString or "").strip().lower()
    if q:
        admissions = [
            a
            for a in admissions
            if q in a.get("Patient Name", "").lower()
            or q in a.get("UHID", "").lower()
            or q in a.get("IPD No", "").lower()
            or q in a.get("Bed No", "").lower()
        ]
    start = payload.page * payload.size
    return {
        "statusCode": 200,
        "count": len(admissions),
        "result": admissions[start : start + payload.size],
        "actions": ["Edit", "View", "Discharge", "Transfer"],
    }


@router.post("/admission")
def save_admission(payload: Dict[str, Any]):
    ipd = load_json("ipd.json")
    admissions = ipd.get("admissions", [])
    next_id = max((a.get("id", 0) for a in admissions), default=0) + 1

    bed_id = payload.get("bedId")
    if bed_id is not None:
        for b in ipd.get("beds", []):
            if b.get("bedid") == bed_id:
                b["allocatedflag"] = True
                b["patientName"] = payload.get("patientName", f"Patient {next_id}")

    record = {
        "id": next_id,
        "admissionId": next_id,
        "patientId": payload.get("patientId", next_id),
        "UHID": payload.get("uhid", f"UHID-{1000 + next_id}"),
        "IPD No": f"IPD-2026-{next_id:03d}",
        "Patient Name": payload.get("patientName", f"Patient {next_id}"),
        "Age": str(payload.get("age", "")),
        "Gender": str(payload.get("gender", "")),
        "Mobile Number": payload.get("mobileNumber", ""),
        "Department": str(payload.get("department", "General Medicine")),
        "Doctor Name": str(payload.get("doctor", "Dr. Aisha Sharma")),
        "Ward": str(payload.get("ward", "General Ward A")),
        "Bed No": str(payload.get("bedNo", "")),
        "Admission Date": date.today().isoformat(),
        "Patient Category": str(payload.get("patientCategory", "Self")),
        "Status": "Admitted",
    }
    admissions.insert(0, record)
    ipd["admissions"] = admissions
    save_json("ipd.json", ipd)
    return {
        "statusCode": 200,
        "message": "Patient admitted successfully",
        "result": record,
    }


@router.get("/employees/getNurseList")
def get_nurse_list():
    ipd = load_json("ipd.json")
    return {"statusCode": 200, "result": ipd.get("nurses", [])}


@router.post("/admission/receivedBy")
def receive_patient(payload: Dict[str, Any]):
    return {"statusCode": 200, "message": "Patient received successfully", "result": payload}


@router.get("/admission/updateMadiClaimAmount/{amount}/{visit_id}")
def update_mediclaim_amount(amount: float, visit_id: int):
    return {
        "statusCode": 200,
        "message": "Mediclaim amount updated",
        "result": {"amount": amount, "visitId": visit_id},
    }


# --- IPD Billing & Admitted Patient Search ---
@router.get("/admission/searchAdmittedPatient")
def search_admitted_patient(searchString: str = ""):
    ipd = load_json("ipd.json")
    q = searchString.strip().lower()
    results = []
    for a in ipd.get("admissions", []):
        name = a.get("Patient Name", "")
        uhid = a.get("UHID", "")
        ipd_no = a.get("IPD No", "")
        mobile = a.get("Mobile Number", "")
        if (
            not q
            or q in name.lower()
            or q in uhid.lower()
            or q in ipd_no.lower()
            or q in mobile.lower()
        ):
            results.append(
                {
                    "id": a["admissionId"],
                    "value": a["admissionId"],
                    "label": f"{ipd_no} | {uhid} | {name} | {mobile}",
                    "admissionId": a["admissionId"],
                    "patientId": a["patientId"],
                    "patientName": name,
                    "uhid": uhid,
                    "ipdNo": ipd_no,
                    "mobileNumber": mobile,
                    "age": a.get("Age", ""),
                    "bedCategoryId": 1,
                    "tariffId": 1,
                }
            )
    return {"statusCode": 200, "result": results}


@router.get("/admission/chargesDetails")
def get_admission_charges_details(admissionId: int = 1):
    ipd = load_json("ipd.json")
    billing = load_json("billing.json")
    adm = next(
        (a for a in ipd.get("admissions", []) if a.get("admissionId") == admissionId),
        ipd["admissions"][0],
    )
    charges = billing.get("ipdChargesByAdmission", {}).get(str(adm["admissionId"]), [])
    return {
        "statusCode": 200,
        "result": {
            "getPatientDetails": {
                "admissionId": adm["admissionId"],
                "patientId": adm["patientId"],
                "patientName": adm.get("Patient Name", ""),
                "mobileNumber": adm.get("Mobile Number", ""),
                "age": adm.get("Age", ""),
                "uhid": adm.get("UHID", ""),
                "ipdNo": adm.get("IPD No", ""),
                "ward": adm.get("Ward", ""),
                "bedNo": adm.get("Bed No", ""),
                "department": adm.get("Department", ""),
                "doctorName": adm.get("Doctor Name", ""),
                "bedCategoryId": 1,
                "tariffId": 1,
            },
            "list": charges,
        },
    }


@router.post("/admission/saveCharges")
def save_ipd_charges(payload: Any):
    return {"statusCode": 200, "message": "IPD charges saved successfully", "result": payload}
