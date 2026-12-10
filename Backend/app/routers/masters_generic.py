from typing import Any, Dict
from fastapi import APIRouter, Request

from app.data_store import load_json, save_json

DATA_FILE = "masters_all.json"

# Normalize URL path aliases -> key in masters_all.json
ALIASES = {
    "country": "countries",
    "states": "state",
    "district": "districts",
    "taluka": "talukas",
    "city": "cities",
    "pincode": "pinCode",
    "areas": "area",
    "cabin": "cabins",
    "ward": "wards",
    "room": "rooms",
    "bed": "beds",
    "gender": "genders",
    "citizenidproof": "citizenidproofs",
    "patientcategory": "patientCategory",
    "refertypes": "refertype",
    "referraldoctor": "referraldoctors",
    "appointmenttypes": "appointmenttype",
    "appointmentbookingsource": "appointmentbooking",
    "dischargetype": "dischargetypes",
    "drugs": "drug",
    "drugmaster": "drug",
    "complaint": "complaints",
    "symptom": "symptoms",
    "allergies": "allergy",
    "icdcode": "icdCode",
    "vitals": "vital",
    "dosefrequency": "frequency",
    "instruction": "instructions",
    "routes": "route",
    "tariff": "tariffs",
    "class": "classtype",
    "group": "groups",
    "subgroup": "subgroups",
    "service": "services",
    "role": "roles",
    "employeetypes": "employeetype",
    "employee": "employees",
    "weekdays": "weekday",
    "category": "categories",
    "parameter": "parameters",
    "parameterunits": "parameterunit",
    "template": "templates",
    "antibiotic": "antibiotics",
    "machine": "machines",
    "test": "tests",
}


def _resolve_key(resource: str, data: Dict[str, Any]) -> str:
    if resource in data:
        return resource
    lower = resource.lower()
    if lower in ALIASES:
        return ALIASES[lower]
    for k in data:
        if k.lower() == lower:
            return k
    return resource


def _label_of(item: Dict[str, Any]) -> str:
    for k, v in item.items():
        if k not in ("id", "Active Status", "active") and isinstance(v, str) and v.strip():
            if "name" in k.lower() or "title" in k.lower() or "type" in k.lower():
                return v
    for k, v in item.items():
        if k not in ("id", "Active Status", "active") and isinstance(v, str) and v.strip():
            return v
    return str(item.get("id", ""))


def _make_generic_router(prefix: str, tag: str) -> APIRouter:
    r = APIRouter(prefix=prefix, tags=[tag])

    @r.post("/{resource}/{list_action}")
    def generic_list(resource: str, list_action: str, payload: Dict[str, Any] = {}):
        data = load_json(DATA_FILE)
        key = _resolve_key(resource, data)
        items = data.get(key, [])
        q = (payload.get("searchString") or "").strip().lower()
        if q:
            items = [i for i in items if any(q in str(v).lower() for v in i.values())]
        page = int(payload.get("page", 0))
        size = int(payload.get("size", 10))
        start = page * size
        return {
            "statusCode": 200,
            "count": len(items),
            "result": items[start : start + size],
            "actions": ["Edit", "Delete"],
        }

    @r.get("/{resource}/search/{search_string}")
    def generic_search(resource: str, search_string: str):
        data = load_json(DATA_FILE)
        key = _resolve_key(resource, data)
        items = data.get(key, [])
        q = search_string.strip().lower()
        return {
            "statusCode": 200,
            "result": [
                {"id": i["id"], "value": i["id"], "label": _label_of(i)}
                for i in items
                if not q or any(q in str(v).lower() for v in i.values())
            ],
        }

    @r.get("/{resource}/dropdown")
    @r.get("/{resource}/dropdown/{rest:path}")
    def generic_dropdown(resource: str, rest: str = ""):
        data = load_json(DATA_FILE)
        key = _resolve_key(resource, data)
        items = data.get(key, [])
        return {
            "statusCode": 200,
            "result": [{"id": i["id"], "value": i["id"], "label": _label_of(i)} for i in items],
        }

    @r.get("/{resource}/{item_id:int}")
    def generic_get(resource: str, item_id: int):
        data = load_json(DATA_FILE)
        key = _resolve_key(resource, data)
        item = next((i for i in data.get(key, []) if i.get("id") == item_id), None)
        return {"statusCode": 200, "result": item}

    @r.get("/{resource}/{unit_id:int}/{item_id:int}")
    def generic_get_with_unit(resource: str, unit_id: int, item_id: int):
        return generic_get(resource, item_id)

    @r.post("/{resource}")
    def generic_create(resource: str, payload: Dict[str, Any]):
        data = load_json(DATA_FILE)
        key = _resolve_key(resource, data)
        items = data.setdefault(key, [])
        next_id = max((i.get("id", 0) for i in items), default=0) + 1
        record = {"id": next_id, "Active Status": True, "active": True, **payload}
        items.insert(0, record)
        save_json(DATA_FILE, data)
        return {"statusCode": 200, "message": "Record added successfully", "result": record}

    @r.put("/{resource}")
    def generic_update(resource: str, payload: Dict[str, Any]):
        data = load_json(DATA_FILE)
        key = _resolve_key(resource, data)
        items = data.get(key, [])
        target_id = payload.get("id")
        for idx, i in enumerate(items):
            if i.get("id") == target_id:
                items[idx] = {**i, **payload}
                save_json(DATA_FILE, data)
                return {"statusCode": 200, "message": "Record updated successfully", "result": items[idx]}
        return {"statusCode": 200, "message": "Record updated", "result": payload}

    @r.delete("/{resource}/{item_id:int}")
    def generic_delete_by_path(resource: str, item_id: int):
        data = load_json(DATA_FILE)
        key = _resolve_key(resource, data)
        data[key] = [i for i in data.get(key, []) if i.get("id") != item_id]
        save_json(DATA_FILE, data)
        return {"statusCode": 200, "message": "Record deleted successfully"}

    @r.delete("/{resource}")
    def generic_delete_by_query(resource: str, request: Request):
        data = load_json(DATA_FILE)
        key = _resolve_key(resource, data)
        qp = request.query_params
        target_id = None
        for k, v in qp.items():
            if k.lower().endswith("id") and v.isdigit():
                target_id = int(v)
                break
        if target_id is not None:
            data[key] = [i for i in data.get(key, []) if i.get("id") != target_id]
            save_json(DATA_FILE, data)
        return {"statusCode": 200, "message": "Record deleted successfully"}

    return r


router = _make_generic_router("/masters", "Masters Generic CRUD")
lims_router = _make_generic_router("/lims", "LIMS Masters Generic CRUD")
user_mgmt_router = _make_generic_router("/api/user-service", "User Management Generic CRUD")
