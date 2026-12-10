from datetime import date
from typing import Any, Dict
from fastapi import APIRouter, Query

from app.data_store import load_json, save_json

router = APIRouter(prefix="/billing", tags=["Billing"])


@router.get("/bill/patientSearch")
def search_patient_for_bill(searchString: str = Query(default="")):
    billing = load_json("billing.json")
    q = searchString.strip().lower()
    results = [
        p
        for p in billing.get("patients", [])
        if not q
        or q in p.get("patientName", "").lower()
        or q in p.get("uhid", "").lower()
        or q in p.get("mobileNumber", "").lower()
    ]
    return {"statusCode": 200, "result": results}


@router.get("/billInfo")
def get_bill_info(visitId: int = Query(default=1)):
    billing = load_json("billing.json")
    records = billing.get("billInfoByVisit", {}).get(str(visitId), [])
    return {"statusCode": 200, "result": records}


@router.post("/billInfo")
def save_bill_info(payload: Dict[str, Any]):
    billing = load_json("billing.json")
    visit_id = str(payload.get("visitId", 1))
    items = payload.get("billInfoList") or payload.get("services") or [payload]
    billing.setdefault("billInfoByVisit", {})[visit_id] = items
    save_json("billing.json", billing)
    return {"statusCode": 200, "message": "Services saved successfully", "result": items}


@router.put("/billInfo/updateBillInfo")
def update_bill_info(payload: Dict[str, Any]):
    return save_bill_info(payload)


@router.get("/bill/billList/{visit_id}")
def get_bill_list(visit_id: int):
    billing = load_json("billing.json")
    bills = billing.get("billsByVisit", {}).get(str(visit_id), [])
    return {
        "statusCode": 200,
        "count": len(bills),
        "result": bills,
        "actions": ["View", "Print"],
    }


@router.post("/bill")
def generate_bill(payload: Dict[str, Any]):
    billing = load_json("billing.json")
    visit_id = str(payload.get("visitId", 1))
    bills = billing.setdefault("billsByVisit", {}).setdefault(visit_id, [])
    next_id = 100 + sum(len(v) for v in billing["billsByVisit"].values()) + 1
    total = payload.get("totalAmount", payload.get("netAmount", 0))
    paid = payload.get("paidAmount", total)
    balance = max(total - paid, 0)
    record = {
        "id": next_id,
        "billId": next_id,
        "visitId": int(visit_id),
        "Bill No": f"BILL-2026-{next_id:03d}",
        "Bill Date": date.today().isoformat(),
        "Total Amount": total,
        "Concession": payload.get("concessionAmount", 0),
        "Net Amount": payload.get("netAmount", total),
        "Paid Amount": paid,
        "Balance Amount": balance,
        "cashBalance": 0,
        "Status": "Paid" if balance == 0 else "Partial",
    }
    bills.insert(0, record)
    save_json("billing.json", billing)
    return {
        "statusCode": 200,
        "message": "Bill generated successfully",
        "result": record,
    }


@router.post("/payment")
def save_payment(payload: Dict[str, Any]):
    billing = load_json("billing.json")
    payments = billing.setdefault("payments", [])
    record = {"id": len(payments) + 1, "date": date.today().isoformat(), **payload}
    payments.append(record)
    save_json("billing.json", billing)
    return {"statusCode": 200, "message": "Payment saved successfully", "result": record}


# --- IPD Billing & Refund Search ---
@router.get("/bill/ipdBillingList/{admission_id}/{bill_type}")
def get_ipd_billing_list(admission_id: int, bill_type: str = "All"):
    billing = load_json("billing.json")
    charges = billing.get("ipdChargesByAdmission", {}).get(str(admission_id), [])
    if bill_type.lower() != "all":
        charges = [
            c for c in charges if c.get("billType", "").lower() == bill_type.lower()
        ]
    return {"statusCode": 200, "result": charges}


@router.get("/bill/patientSearchOnRefund")
def patient_search_on_refund(searchString: str = Query(default="")):
    return search_patient_for_bill(searchString=searchString)


# --- Bill Settlement & Cancellation ---
@router.post("/bill/BillListSettlement")
def get_bill_list_settlement(payload: Dict[str, Any]):
    billing = load_json("billing.json")
    bills = billing.get("settlementBills", [])
    category = (payload.get("patientCategory") or "").strip().lower()
    is_ipd = payload.get("isIpd")
    filtered = [
        b
        for b in bills
        if (not category or b.get("patientCategory", "").lower() == category)
        and (is_ipd is None or b.get("isIpd") == is_ipd or category == "self")
    ]
    return {"statusCode": 200, "count": len(filtered), "result": filtered}


@router.post("/billSettlement")
def save_bill_settlement(payload: Dict[str, Any]):
    billing = load_json("billing.json")
    settled_ids = {
        b.get("id") for b in payload.get("billId", []) if isinstance(b, dict)
    }
    for bill in billing.get("settlementBills", []):
        if bill.get("billId") in settled_ids or bill.get("id") in settled_ids:
            bill["Paid Amount"] = bill["totalAmount"]
            bill["OutStanding"] = 0
            bill["Status"] = "Settled"
    save_json("billing.json", billing)
    return {
        "statusCode": 200,
        "message": "Bill settled successfully",
        "result": payload,
    }


@router.get("/bill/billListOnCancellation/{search_id}")
def get_bill_list_on_cancellation(search_id: int):
    billing = load_json("billing.json")
    bills = [
        b
        for b in billing.get("settlementBills", [])
        if b.get("patientId") == search_id or b.get("billId") == search_id
    ]
    return {"statusCode": 200, "count": len(bills), "result": bills}


# --- Patient Advance ---
@router.get("/payment/patientDetails/{search_string}")
def get_patient_advance_details(search_string: str):
    billing = load_json("billing.json")
    q = search_string.strip().lower()
    patients = billing.get("patients", [])
    matched = next(
        (
            p
            for p in patients
            if str(p.get("id")) == q
            or str(p.get("patientId")) == q
            or q in p.get("patientName", "").lower()
            or q in p.get("uhid", "").lower()
            or q in p.get("mobileNumber", "").lower()
        ),
        patients[0],
    )
    balance = matched.get("cashBalance", 0)
    history = [
        {
            "id": 1,
            "paymentId": 1,
            "Receipt No": f"ADV-2026-{matched['id']:03d}",
            "Payment Date": matched.get("visitDate", "2026-12-10"),
            "Payment Type": "Cash",
            "Amount": balance,
            "Status": "Paid",
        }
    ] if balance > 0 else []
    return {
        "statusCode": 200,
        "result": {
            "id": matched["id"],
            "patientName": matched.get("patientName", ""),
            "mobileNumber": matched.get("mobileNumber", ""),
            "age": matched.get("age", ""),
            "uhid": matched.get("uhid", ""),
            "cashBalance": balance,
            "panNumber": "ABCDE1234F",
            "paymentResponseDto": history,
        },
    }


# --- Refund Screen (/billing/refund & /billing/paymentrefund) ---
@router.post("/group/grouplist")
def fetch_all_refunds(payload: Dict[str, Any]):
    billing = load_json("billing.json")
    refunds = billing.get("refunds", [])
    q = (payload.get("searchString") or "").strip().lower()
    if q:
        refunds = [
            r
            for r in refunds
            if q in r.get("Patient Name", "").lower()
            or q in r.get("UHID", "").lower()
            or q in r.get("Receipt No", "").lower()
            or q in r.get("Bill No", "").lower()
        ]
    page = int(payload.get("page", 0))
    size = int(payload.get("size", 10))
    start = page * size
    return {
        "statusCode": 200,
        "count": len(refunds),
        "result": refunds[start : start + size],
        "actions": ["Edit", "Delete"],
    }


@router.get("/groups/search/{search_string}")
def auto_search_refund(search_string: str):
    billing = load_json("billing.json")
    q = search_string.strip().lower()
    results = [
        {
            "id": r["id"],
            "value": r["id"],
            "label": f"{r['Receipt No']} | {r['UHID']} | {r['Patient Name']}",
        }
        for r in billing.get("refunds", [])
        if not q
        or q in r.get("Patient Name", "").lower()
        or q in r.get("UHID", "").lower()
        or q in r.get("Receipt No", "").lower()
    ]
    return {"statusCode": 200, "result": results}


@router.get("/groups/dropdown")
def get_refund_dropdown():
    billing = load_json("billing.json")
    return {
        "statusCode": 200,
        "result": [
            {"id": r["id"], "value": r["id"], "label": f"{r['Receipt No']} - {r['Patient Name']}"}
            for r in billing.get("refunds", [])
        ],
    }


@router.get("/groups/{refund_id}")
def get_refund_by_id(refund_id: int):
    billing = load_json("billing.json")
    item = next((r for r in billing.get("refunds", []) if r["id"] == refund_id), None)
    return {"statusCode": 200, "result": item}


@router.post("/groups")
def add_new_refund(payload: Dict[str, Any]):
    billing = load_json("billing.json")
    refunds = billing.setdefault("refunds", [])
    next_id = max((r.get("id", 0) for r in refunds), default=0) + 1
    record = {
        "id": next_id,
        "Receipt No": f"REF-2026-{next_id:03d}",
        "Refund Date": date.today().isoformat(),
        "UHID": payload.get("uhid", "UHID-1001"),
        "Patient Name": payload.get("patientName", "Demo Patient"),
        "Bill No": payload.get("billNo", f"BILL-2026-{next_id:03d}"),
        "Refund Amount": payload.get("refundAmount", 0),
        "Payment Mode": payload.get("paymentMode", "Cash"),
        "Reason": payload.get("reason", "Refund"),
        "Status": "Approved",
    }
    refunds.insert(0, record)
    save_json("billing.json", billing)
    return {"statusCode": 200, "message": "Refund added successfully", "result": record}


@router.put("/groups")
def update_refund(payload: Dict[str, Any]):
    billing = load_json("billing.json")
    refunds = billing.get("refunds", [])
    target_id = payload.get("id")
    for idx, r in enumerate(refunds):
        if r.get("id") == target_id:
            refunds[idx] = {**r, **payload}
            save_json("billing.json", billing)
            return {"statusCode": 200, "message": "Refund updated", "result": refunds[idx]}
    return {"statusCode": 404, "message": "Refund not found"}


@router.delete("/groups/{refund_id}")
def delete_refund(refund_id: int):
    billing = load_json("billing.json")
    refunds = billing.get("refunds", [])
    billing["refunds"] = [r for r in refunds if r.get("id") != refund_id]
    save_json("billing.json", billing)
    return {"statusCode": 200, "message": "Refund deleted successfully"}


@router.get("/bill/billListCancelled/{search_id}")
def get_cancelled_bills_for_refund(search_id: int):
    billing = load_json("billing.json")
    bills = [
        b
        for b in billing.get("settlementBills", [])
        if b.get("patientId") == search_id or b.get("id") == search_id
    ]
    return {"statusCode": 200, "count": len(bills), "result": bills or billing.get("settlementBills", [])[:2]}


@router.get("/bill/serviceListByBillId/{bill_id}")
def get_service_list_by_bill_id(bill_id: int):
    billing = load_json("billing.json")
    services = billing.get("billInfoByVisit", {}).get("1", [])
    return {"statusCode": 200, "result": services}


@router.post("/advanceRefund")
def save_refund_details(payload: Dict[str, Any]):
    return add_new_refund(payload)


@router.post("/advanceRefund/advance")
def save_refund_advance_details(payload: Dict[str, Any]):
    return add_new_refund(payload)
