from datetime import date, datetime
from fastapi import APIRouter

from app.data_store import load_json

router = APIRouter(prefix="/masters", tags=["Masters"])


def _masters():
    return load_json("masters.json")


def _ok(result):
    return {"statusCode": 200, "result": result}


# --- System Date & Age Calculation ---
@router.get("/api/getDate")
def get_system_date():
    return _ok(date.today().isoformat())


@router.get("/calculateAge/{dob}")
def calculate_age_from_dob(dob: str):
    today = date.today()
    try:
        birth = datetime.strptime(dob[:10], "%Y-%m-%d").date()
    except ValueError:
        birth = today
    years = today.year - birth.year - ((today.month, today.day) < (birth.month, birth.day))
    months = (today.month - birth.month - (today.day < birth.day)) % 12
    days = (today.day - birth.day) % 30
    return _ok({"years": max(years, 0), "months": max(months, 0), "days": max(days, 0)})


@router.get("/calculateAge/getDob/{age}")
def calculate_dob_from_age(age: int):
    today = date.today()
    birth_year = max(today.year - age, 1900)
    try:
        dob = date(birth_year, today.month, today.day)
    except ValueError:
        dob = date(birth_year, today.month, 28)
    return _ok({"localDate": dob.isoformat(), "years": age, "months": 0, "days": 0})


# --- Simple Master Dropdowns ---
@router.get("/isd/dropdown")
def isd_dropdown():
    return _ok(_masters()["isd"])


@router.get("/prefix/dropdown")
def prefix_dropdown():
    return _ok(_masters()["prefix"])


@router.get("/genders/dropdown")
def genders_dropdown():
    return _ok(_masters()["genders"])


@router.get("/bloodgroups/dropdown")
def bloodgroups_dropdown():
    return _ok(_masters()["bloodgroups"])


@router.get("/maritalstatus/dropdown")
def maritalstatus_dropdown():
    return _ok(_masters()["maritalstatus"])


@router.get("/nationality/dropdown")
def nationality_dropdown():
    return _ok(_masters()["nationality"])


@router.get("/citizenidproofs/dropdown")
def citizenidproofs_dropdown():
    return _ok(_masters()["citizenidproofs"])


@router.get("/refertype/dropdown")
def refertype_dropdown():
    return _ok(_masters()["refertype"])


@router.get("/referraldoctors/dropdown")
def referraldoctors_dropdown():
    return _ok(_masters()["referraldoctors"])


@router.get("/patienttype/dropdown")
def patienttype_dropdown():
    return _ok(_masters()["patienttype"])


@router.get("/patientsource/dropdown")
def patientsource_dropdown():
    return _ok(_masters()["patientsource"])


@router.get("/visittype/dropdown")
def visittype_dropdown():
    return _ok(_masters()["visittype"])


@router.get("/patientCategory/dropdown")
def patient_category_dropdown():
    return _ok(_masters()["patientCategory"])


@router.get("/company/dropdown/{patient_category}")
def company_dropdown(patient_category: str):
    companies = _masters()["company"]
    filtered = [
        c for c in companies if c.get("patientCategory", "").lower() == patient_category.lower()
    ]
    return _ok(filtered or companies)


@router.get("/tariffs/dropdown")
def tariffs_dropdown():
    return _ok(_masters()["tariffs"])


@router.get("/cabins/dropdown")
def cabins_dropdown():
    return _ok(_masters()["cabins"])


@router.get("/patientrelationship/dropdown")
def patient_relationship_dropdown():
    return _ok(_masters()["patientrelationship"])


@router.get("/units/dropdown")
def units_dropdown():
    return _ok(_masters()["units"])


# --- Hierarchical Organization & Doctors ---
@router.get("/departments/departmentdropdown/{unit_id}")
def department_dropdown(unit_id: int):
    depts = _masters()["departments"]
    filtered = [d for d in depts if d.get("unitId") == unit_id]
    return _ok(filtered or depts)


@router.get("/subdepartments/dropdown/{department_id}")
def subdepartment_dropdown(department_id: int):
    subs = _masters()["subdepartments"]
    filtered = [s for s in subs if s.get("departmentId") == department_id]
    return _ok(filtered or subs)


@router.get("/employees/dropdown/{department_id}")
def employees_dropdown(department_id: int):
    docs = _masters()["doctors"]
    filtered = [d for d in docs if d.get("departmentId") == department_id]
    return _ok(filtered or docs)


# --- Address Hierarchy & Pincode ---
@router.get("/countries/dropdown")
def countries_dropdown():
    return _ok(_masters()["countries"])


@router.get("/state/dropdown/{country_id}")
def state_dropdown(country_id: int):
    items = _masters()["states"]
    return _ok([s for s in items if s.get("countryId") == country_id] or items)


@router.get("/districts/dropdown/{state_id}")
def district_dropdown(state_id: int):
    items = _masters()["districts"]
    return _ok([d for d in items if d.get("stateId") == state_id] or items)


@router.get("/talukas/dropdown/{district_id}")
def taluka_dropdown(district_id: int):
    items = _masters()["talukas"]
    return _ok([t for t in items if t.get("districtId") == district_id] or items)


@router.get("/cities/dropdown/{taluka_id}")
def city_dropdown(taluka_id: int):
    items = _masters()["cities"]
    return _ok([c for c in items if c.get("talukaId") == taluka_id] or items)


@router.get("/area/dropdown/{pincode_id}")
def area_dropdown(pincode_id: int):
    items = _masters()["areas"]
    return _ok([a for a in items if a.get("pincodeId") == pincode_id] or items)


@router.get("/pinCode/search/{search_key}")
def search_pincode(search_key: str):
    items = _masters()["pincodes"]
    q = search_key.strip()
    return _ok([p for p in items if q in p["label"]])


@router.get("/pinCode/{pincode_id}")
def pincode_details(pincode_id: int):
    m = _masters()
    pin = next((p for p in m["pincodes"] if p["id"] == pincode_id), m["pincodes"][0])
    city = next((c for c in m["cities"] if c["id"] == pin["cityId"]), m["cities"][0])
    taluka = next((t for t in m["talukas"] if t["id"] == pin["talukaId"]), m["talukas"][0])
    district = next((d for d in m["districts"] if d["id"] == pin["districtId"]), m["districts"][0])
    state = next((s for s in m["states"] if s["id"] == pin["stateId"]), m["states"][0])
    country = next((c for c in m["countries"] if c["id"] == pin["countryId"]), m["countries"][0])

    return _ok(
        {
            "id": pin["id"],
            "value": pin["value"],
            "label": pin["label"],
            "city": {
                "id": city["id"],
                "value": city["value"],
                "label": city["label"],
                "taluka": {
                    "id": taluka["id"],
                    "value": taluka["value"],
                    "label": taluka["label"],
                    "district": {
                        "id": district["id"],
                        "value": district["value"],
                        "label": district["label"],
                        "state": {
                            "id": state["id"],
                            "value": state["value"],
                            "label": state["label"],
                            "country": {
                                "id": country["id"],
                                "value": country["value"],
                                "label": country["label"],
                            },
                        },
                    },
                },
            },
        }
    )


# --- EMR Master Lookups ---
def _emr_masters():
    return load_json("emr.json")["masters"]


def _search(items, key: str):
    q = key.strip().lower()
    return [i for i in items if not q or q in i.get("label", "").lower()]


@router.get("/complaints/search/{search_key}")
def search_complaints(search_key: str):
    return _ok(_search(_emr_masters()["complaints"], search_key))


@router.get("/documenttype/dropdown")
def documenttype_dropdown():
    return _ok(_emr_masters()["documenttype"])


@router.get("/icdCode/search/{search_key}")
def search_icd_code(search_key: str):
    return _ok(_search(_emr_masters()["icdCode"], search_key))


@router.get("/allergy/search/{search_key}")
def search_allergy(search_key: str):
    return _ok(_search(_emr_masters()["allergy"], search_key))


@router.get("/tests/testtypedropdown")
def test_type_dropdown():
    return _ok(_emr_masters()["testTypes"])


@router.get("/tests/investigation/{test_id}")
def investigation_by_test_type(test_id: int):
    items = _emr_masters()["investigations"]
    return _ok([i for i in items if i.get("testTypeId") == test_id] or items)


@router.get("/symptoms/search/{search_key}")
def search_symptoms(search_key: str):
    return _ok(_search(_emr_masters()["symptoms"], search_key))


@router.get("/services/search/{search_key}")
def search_services(search_key: str):
    return _ok(_search(_emr_masters()["services"], search_key))


@router.get("/drugmaster/search/{prescription_name}/{search_key}")
def search_drugs(prescription_name: str, search_key: str):
    return _ok(_search(_emr_masters()["drugs"], search_key))


@router.get("/instructions/search/{search_key}")
def search_instructions(search_key: str):
    return _ok(_search(_emr_masters()["instructions"], search_key))


@router.get("/frequency/dropdown")
def frequency_dropdown():
    return _ok(_emr_masters()["frequency"])


@router.get("/dose/dropdown")
def dose_dropdown():
    return _ok(_emr_masters()["dose"])


@router.get("/route/dropdown")
def route_dropdown():
    return _ok(_emr_masters()["route"])


@router.get("/departments/dropdown")
def all_departments_dropdown():
    return _ok(_masters()["departments"])


# --- Appointment Masters & Doctor Time Slots ---
@router.get("/appointmentbooking/dropdown")
def appointment_booking_source_dropdown():
    return _ok(
        [
            {"id": 1, "value": 1, "label": "Walk-In"},
            {"id": 2, "value": 2, "label": "Phone"},
            {"id": 3, "value": 3, "label": "Online Portal"},
        ]
    )


@router.get("/appointmenttype/dropdown")
def appointment_type_dropdown():
    return _ok(
        [
            {"id": 1, "value": 1, "label": "New Consultation"},
            {"id": 2, "value": 2, "label": "Follow-Up"},
            {"id": 3, "value": 3, "label": "Health Checkup"},
        ]
    )


@router.get("/api/doctorSchedule/getSlotsDetails")
def get_doctor_slots(appointmentDate: str = "", doctorId: int = 1):
    slots = [
        {"slotId": 1, "fromTime": "09:00:00", "fromTimeDisplay": "09:00 AM", "toTime": "09:30:00", "toTimeDisplay": "09:30 AM", "isBooked": False, "status": "Available"},
        {"slotId": 2, "fromTime": "09:30:00", "fromTimeDisplay": "09:30 AM", "toTime": "10:00:00", "toTimeDisplay": "10:00 AM", "isBooked": False, "status": "Available"},
        {"slotId": 3, "fromTime": "10:00:00", "fromTimeDisplay": "10:00 AM", "toTime": "10:30:00", "toTimeDisplay": "10:30 AM", "isBooked": True, "status": "Booked"},
        {"slotId": 4, "fromTime": "10:30:00", "fromTimeDisplay": "10:30 AM", "toTime": "11:00:00", "toTimeDisplay": "11:00 AM", "isBooked": False, "status": "Available"},
        {"slotId": 5, "fromTime": "11:00:00", "fromTimeDisplay": "11:00 AM", "toTime": "11:30:00", "toTimeDisplay": "11:30 AM", "isBooked": False, "status": "Available"},
        {"slotId": 6, "fromTime": "11:30:00", "fromTimeDisplay": "11:30 AM", "toTime": "12:00:00", "toTimeDisplay": "12:00 PM", "isBooked": False, "status": "Available"},
        {"slotId": 7, "fromTime": "14:00:00", "fromTimeDisplay": "02:00 PM", "toTime": "14:30:00", "toTimeDisplay": "02:30 PM", "isBooked": False, "status": "Available"},
        {"slotId": 8, "fromTime": "14:30:00", "fromTimeDisplay": "02:30 PM", "toTime": "15:00:00", "toTimeDisplay": "03:00 PM", "isBooked": False, "status": "Available"},
    ]
    return _ok({"appointmentDate": appointmentDate, "doctorId": doctorId, "slots": slots})


# --- Billing Masters ---
@router.get("/services/getServiceByName/{service_name}")
def get_service_by_name(service_name: str):
    catalog = load_json("billing.json").get("servicesCatalog", [])
    q = service_name.strip().lower()
    return _ok([s for s in catalog if not q or q in s.get("serviceName", "").lower()])


@router.get("/paymentType/dropdown")
def payment_type_dropdown():
    return _ok(
        [
            {"id": 1, "value": 1, "label": "Cash"},
            {"id": 2, "value": 2, "label": "Card"},
            {"id": 3, "value": 3, "label": "UPI"},
            {"id": 4, "value": 4, "label": "Insurance"},
        ]
    )


@router.get("/services/serviceAutocompleteOnIpdCharges")
def service_autocomplete_ipd(
    bedCategory: str = "", searchString: str = "", tariff: str = ""
):
    return get_service_by_name(searchString)


@router.get("/employees/getDoctorListShareApplicable/{unit_id}")
def doctor_list_share_applicable(unit_id: int):
    return _ok(_masters()["doctors"])


@router.get("/company/dropdown/")
def all_companies_dropdown():
    return _ok(_masters()["company"])


@router.get("/cancelBill/dropdown")
def cancel_bill_reason_dropdown():
    return _ok(
        [
            {"id": 1, "value": 1, "label": "Duplicate Billing"},
            {"id": 2, "value": 2, "label": "Service Cancelled"},
            {"id": 3, "value": 3, "label": "Excess Advance Deposit"},
            {"id": 4, "value": 4, "label": "Patient Request"},
        ]
    )
