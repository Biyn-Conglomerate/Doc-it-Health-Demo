from datetime import date
from typing import Any, Dict, Optional
from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel

from app.data_store import load_json, save_json

router = APIRouter(prefix="/opd", tags=["OPD"])


class ListRequest(BaseModel):
    fromDate: Optional[str] = None
    toDate: Optional[str] = None
    page: int = 0
    size: int = 10
    searchString: str = ""


# --- Appointments ---
@router.post("/appointment/appointmentList")
def get_appointment_list(payload: ListRequest):
    appointments = load_json("appointments.json")
    q = (payload.searchString or "").strip().lower()
    if q:
        appointments = [
            a
            for a in appointments
            if q in a.get("Patient Name", "").lower()
            or q in a.get("Doctor Name", "").lower()
            or q in a.get("Department Name", "").lower()
            or q in a.get("Mobile Number", "").lower()
        ]
    start = payload.page * payload.size
    return {
        "statusCode": 200,
        "count": len(appointments),
        "result": appointments[start : start + payload.size],
        "actions": ["Edit", "Delete", "Reschedule", "Cancel", "View"],
    }


@router.post("/appointment/autocompleteMobileNumber/{search_key}")
def appointment_autocomplete_mobile(search_key: str):
    appointments = load_json("appointments.json")
    q = search_key.strip().lower()
    results = [
        {
            "id": a["id"],
            "value": a.get("Mobile Number", ""),
            "label": f"{a.get('Mobile Number', '')} | {a.get('Patient Name', '')}",
            "mobileNumber": a.get("Mobile Number", ""),
            "patientName": a.get("Patient Name", ""),
        }
        for a in appointments
        if not q
        or q in a.get("Mobile Number", "").lower()
        or q in a.get("Patient Name", "").lower()
    ]
    return {"statusCode": 200, "result": results}


@router.post("/appointment")
def create_appointment(payload: Dict[str, Any]):
    appointments = load_json("appointments.json")
    next_id = max((a.get("id", 0) for a in appointments), default=0) + 1
    first = payload.get("firstName", "").strip()
    last = payload.get("lastName", "").strip()
    full_name = " ".join(x for x in [first, last] if x) or payload.get(
        "patientName", f"Patient {next_id}"
    )

    def _lbl(val, fallback=""):
        return val.get("label", fallback) if isinstance(val, dict) else (val or fallback)

    record = {
        "id": next_id,
        "Appointment Id": 100 + next_id,
        "Patient Name": full_name,
        "Doctor Name": _lbl(payload.get("doctor"), "Dr. Aisha Sharma"),
        "Department Name": _lbl(payload.get("department"), "Cardiology"),
        "Appointment Date": str(payload.get("appointmentDate", date.today().isoformat()))[:10],
        "Appointment time": payload.get("appointmentTime", payload.get("fromTime", "10:00 AM")),
        "Mobile Number": payload.get("mobileNumber", ""),
        "Appointment Status": "Confirmed",
        "Status": "Confirmed",
    }
    appointments.insert(0, record)
    save_json("appointments.json", appointments)
    return {
        "statusCode": 200,
        "message": "Appointment booked successfully",
        "result": record,
    }


@router.post("/appointment/reschedule")
def reschedule_appointment(payload: Dict[str, Any]):
    appointments = load_json("appointments.json")
    appt_id = payload.get("appointmentId") or payload.get("id")
    for a in appointments:
        if a.get("id") == appt_id or a.get("Appointment Id") == appt_id:
            if payload.get("appointmentDate"):
                a["Appointment Date"] = str(payload["appointmentDate"])[:10]
            if payload.get("appointmentTime") or payload.get("fromTime"):
                a["Appointment time"] = payload.get("appointmentTime") or payload.get("fromTime")
            a["Appointment Status"] = "Rescheduled"
            a["Status"] = "Rescheduled"
            save_json("appointments.json", appointments)
            return {
                "statusCode": 200,
                "message": "Appointment rescheduled successfully",
                "result": a,
            }
    raise HTTPException(status_code=404, detail="Appointment not found")


@router.get("/appointment/cancel/{appointment_id}/{reason}")
def cancel_appointment(appointment_id: int, reason: str):
    appointments = load_json("appointments.json")
    for a in appointments:
        if a.get("id") == appointment_id or a.get("Appointment Id") == appointment_id:
            a["Appointment Status"] = "Cancelled"
            a["Status"] = "Cancelled"
            a["cancelReason"] = reason
            save_json("appointments.json", appointments)
            return {
                "statusCode": 200,
                "message": "Appointment cancelled",
                "result": a,
            }
    raise HTTPException(status_code=404, detail="Appointment not found")


@router.get("/appointment/getDepartmentsByUnit/{unit_id}")
def get_departments_by_unit(unit_id: int):
    depts = load_json("masters.json")["departments"]
    filtered = [d for d in depts if d.get("unitId") == unit_id]
    return {"statusCode": 200, "result": filtered or depts}


@router.get("/appointment/getAppointmentDetails/{appointment_id}")
def get_appointment_details(appointment_id: int):
    appointments = load_json("appointments.json")
    appt = next(
        (
            a
            for a in appointments
            if a.get("id") == appointment_id or a.get("Appointment Id") == appointment_id
        ),
        None,
    )
    if not appt:
        raise HTTPException(status_code=404, detail="Appointment not found")
    return {"statusCode": 200, "result": appt}


# --- Patient Info (Registration & Patient List) ---
@router.post("/patientInfo/patientlist")
def get_patient_list(payload: ListRequest):
    patients = load_json("patients.json")
    q = (payload.searchString or "").strip().lower()
    if q:
        patients = [
            p
            for p in patients
            if q in p.get("Patient Name", "").lower()
            or q in p.get("UHID", "").lower()
            or q in p.get("Mobile Number", "").lower()
        ]
    start = payload.page * payload.size
    table_rows = [
        {
            "id": p["id"],
            "UHID": p.get("UHID", f"UHID-{1000 + p['id']}"),
            "Patient Name": p.get("Patient Name", ""),
            "Gender": p.get("Gender", ""),
            "Age": p.get("Age", ""),
            "Mobile Number": p.get("Mobile Number", ""),
            "Registration Date": p.get("Registration Date", ""),
            "Status": p.get("Status", "Active"),
            "visitStatus": p.get("visitStatus", "completed"),
        }
        for p in patients[start : start + payload.size]
    ]
    return {
        "statusCode": 200,
        "count": len(patients),
        "result": table_rows,
        "privileges": [
            {"permission": "Edit", "routerLink": "/opd/patientregistrationform"},
            {"permission": "View", "routerLink": "/opd/patientregistrationform"},
        ],
        "actions": ["Edit", "View"],
    }


@router.get("/patientInfo/patientAutocompleteOnList")
def patient_autocomplete_on_list(searchString: str = Query(default="")):
    patients = load_json("patients.json")
    q = searchString.strip().lower()
    results = []
    for p in patients:
        name = p.get("Patient Name", "")
        mobile = p.get("Mobile Number", "")
        uhid = p.get("UHID", f"UHID-{1000 + p['id']}")
        if not q or q in name.lower() or q in mobile.lower() or q in uhid.lower():
            results.append(
                {
                    "id": p["id"],
                    "value": p["id"],
                    "label": f"{uhid} | {name} | {mobile}",
                    "patientName": name,
                    "mobileNumber": mobile,
                    "uhid": uhid,
                }
            )
    return {"statusCode": 200, "result": results}


@router.get("/patientInfo/patientAutocomplete/{search_key}")
def patient_autocomplete_by_key(search_key: str):
    return patient_autocomplete_on_list(searchString=search_key)


@router.get("/patientInfo/patientInfoById/{patient_id}")
def get_patient_by_id(patient_id: int):
    patients = load_json("patients.json")
    patient = next((p for p in patients if p["id"] == patient_id), None)
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    return {"statusCode": 200, "result": patient}


@router.post("/patientInfo")
def register_patient(payload: Dict[str, Any]):
    patients = load_json("patients.json")
    next_id = max((p.get("id", 0) for p in patients), default=0) + 1
    first = payload.get("firstName", "").strip()
    middle = payload.get("middleName", "").strip()
    last = payload.get("lastName", "").strip()
    full_name = " ".join(part for part in [first, middle, last] if part) or payload.get(
        "Patient Name", f"Patient {next_id}"
    )
    gender_obj = payload.get("gender")
    gender_label = (
        gender_obj.get("label", "") if isinstance(gender_obj, dict) else str(gender_obj or "")
    )
    age_val = payload.get("age", "")
    uhid = f"UHID-{1000 + next_id}"

    record = {
        **payload,
        "id": next_id,
        "UHID": uhid,
        "uhid": uhid,
        "Patient Name": full_name,
        "Gender": gender_label,
        "Age": f"{age_val} Y" if str(age_val).isdigit() else str(age_val),
        "Mobile Number": payload.get("mobileNumber", payload.get("Mobile Number", "")),
        "Registration Date": date.today().isoformat(),
        "Status": "Active",
    }
    patients.insert(0, record)
    save_json("patients.json", patients)
    return {
        "statusCode": 200,
        "message": "Patient registered successfully",
        "result": record,
    }


@router.put("/patientInfo")
def update_patient(payload: Dict[str, Any]):
    patients = load_json("patients.json")
    target_id = payload.get("id")
    for idx, p in enumerate(patients):
        if p.get("id") == target_id:
            updated = {**p, **payload}
            first = updated.get("firstName", "").strip()
            middle = updated.get("middleName", "").strip()
            last = updated.get("lastName", "").strip()
            if first or last:
                updated["Patient Name"] = " ".join(x for x in [first, middle, last] if x)
            patients[idx] = updated
            save_json("patients.json", patients)
            return {
                "statusCode": 200,
                "message": "Patient updated successfully",
                "result": updated,
            }
    raise HTTPException(status_code=404, detail="Patient not found")


# --- Patient Visits (Visit List & Quick Visit) ---
@router.post("/patientVisit/patientVisitList")
def get_visit_list(payload: ListRequest):
    visits = load_json("visits.json")
    q = (payload.searchString or "").strip().lower()
    if q:
        visits = [
            v
            for v in visits
            if q in v.get("Patient Name", "").lower()
            or q in v.get("UHID", "").lower()
            or q in v.get("Mobile Number", "").lower()
            or q in v.get("Doctor Name", "").lower()
        ]
    start = payload.page * payload.size
    return {
        "statusCode": 200,
        "count": len(visits),
        "result": visits[start : start + payload.size],
        "actions": ["Edit", "View", "Call"],
    }


@router.get("/patientVisit/PatientAutocompleteOnVisitList/{search_key}")
def visit_autocomplete(search_key: str):
    visits = load_json("visits.json")
    q = search_key.strip().lower()
    results = [
        {
            "id": v["id"],
            "value": v["id"],
            "label": f"{v.get('UHID', '')} | {v.get('Patient Name', '')} | {v.get('Mobile Number', '')}",
            "mobileNumber": v.get("Mobile Number", ""),
        }
        for v in visits
        if not q
        or q in v.get("Patient Name", "").lower()
        or q in v.get("UHID", "").lower()
        or q in v.get("Mobile Number", "").lower()
    ]
    return {"statusCode": 200, "result": results}


@router.post("/patientVisit")
def register_patient_visit(payload: Dict[str, Any]):
    visits = load_json("visits.json")
    next_id = max((v.get("id", 0) for v in visits), default=0) + 1

    def _label(val, fallback=""):
        return val.get("label", fallback) if isinstance(val, dict) else (val or fallback)

    record = {
        "id": next_id,
        "patientVisitId": next_id,
        "patientId": payload.get("patientId", next_id),
        "Visit Number": f"VST-2026-{next_id:03d}",
        "UHID": payload.get("uhid", f"UHID-{1000 + next_id}"),
        "Patient Name": payload.get("patientName", payload.get("Patient Name", f"Patient {next_id}")),
        "Mobile Number": payload.get("mobileNumber", ""),
        "Department": _label(payload.get("department"), "General Medicine"),
        "Doctor Name": _label(payload.get("employee"), "Dr. Aisha Sharma"),
        "Visit Date": date.today().isoformat(),
        "Visit Type": _label(payload.get("visitType"), "OPD Consultation"),
        "Patient Category": _label(payload.get("patientCategory"), "Self"),
        "Status": "Waiting",
    }
    visits.insert(0, record)
    save_json("visits.json", visits)
    return {
        "statusCode": 200,
        "message": "Patient visit registered successfully",
        "result": record,
    }


@router.get("/patientVisit/call/{visit_id}")
def call_patient_visit(visit_id: int):
    visits = load_json("visits.json")
    for v in visits:
        if v.get("id") == visit_id or v.get("patientVisitId") == visit_id:
            v["Status"] = "Ongoing"
            save_json("visits.json", visits)
            return {"statusCode": 200, "message": "Patient called", "result": v}
    raise HTTPException(status_code=404, detail="Visit not found")


# --- OPD EMR ---
@router.get("/patientemr/getPatientInfoForEmr")
def get_patient_info_for_emr(
    patientId: int = Query(default=1),
    visitId: int = Query(default=1),
    visitNumber: str = Query(default="VST-2026-001"),
):
    patients = load_json("patients.json")
    visits = load_json("visits.json")
    patient = next((p for p in patients if p["id"] == patientId), patients[0])
    patient_visits = [
        {
            "visitId": v["id"],
            "visitNumber": v["Visit Number"],
            "visitDate": v["Visit Date"],
            "department": v["Department"],
            "doctorName": v["Doctor Name"],
            "status": v["Status"],
        }
        for v in visits
        if v.get("patientId") == patient["id"]
    ]
    return {
        "statusCode": 200,
        "result": {
            "id": patient["id"],
            "patientId": patient["id"],
            "uhid": patient.get("UHID", f"UHID-{1000 + patient['id']}"),
            "patientName": patient.get("Patient Name", ""),
            "age": patient.get("Age", ""),
            "gender": patient.get("Gender", ""),
            "mobileNumber": patient.get("Mobile Number", ""),
            "visitId": visitId,
            "visitNumber": visitNumber,
            "visits": patient_visits,
        },
    }


@router.get("/patientemr/getPatientVitals")
def get_patient_vitals(patientId: int = Query(default=1)):
    emr = load_json("emr.json")
    return {"statusCode": 200, "result": emr.get("vitalsHistory", [])}


@router.get("/patientemr/getPreviousPrescription")
def get_previous_prescription(patientId: int = Query(default=1)):
    emr = load_json("emr.json")
    first_assessment = next(iter(emr.get("assessments", {}).values()), {})
    return {"statusCode": 200, "result": first_assessment.get("prescriptions", [])}


@router.post("/patientemr/getPatientAssessmentDetails")
def get_patient_assessment_details(payload: Dict[str, Any]):
    emr = load_json("emr.json")
    assessments = emr.get("assessments", {})
    visit_num = payload.get("visitNumber")
    if isinstance(visit_num, list) and visit_num:
        visit_num = visit_num[0]
    assessment = assessments.get(visit_num) or next(iter(assessments.values()), {})
    return {"statusCode": 200, "result": assessment}


@router.post("/patientemr")
def save_emr_data(payload: Dict[str, Any]):
    emr = load_json("emr.json")
    visit_num = payload.get("visitNumber") or "VST-2026-001"
    emr.setdefault("assessments", {})[visit_num] = payload
    save_json("emr.json", emr)
    return {
        "statusCode": 200,
        "message": "EMR saved successfully",
        "result": payload,
    }
