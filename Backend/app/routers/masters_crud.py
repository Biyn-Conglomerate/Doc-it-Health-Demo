from typing import Any, Dict, Optional
from fastapi import APIRouter, HTTPException, Query

from app.data_store import load_json, save_json

router = APIRouter(prefix="/masters", tags=["Masters CRUD"])

DATA_FILE = "masters_org.json"


def _list_items(collection: str, payload: Dict[str, Any]):
    data = load_json(DATA_FILE)
    items = data.get(collection, [])
    q = (payload.get("searchString") or "").strip().lower()
    if q:
        items = [
            i for i in items if any(q in str(v).lower() for v in i.values())
        ]
    page = int(payload.get("page", 0))
    size = int(payload.get("size", 10))
    start = page * size
    return {
        "statusCode": 200,
        "count": len(items),
        "result": items[start : start + size],
        "actions": ["Edit", "Delete"],
    }


def _search_items(collection: str, search_string: str, label_key: str):
    items = load_json(DATA_FILE).get(collection, [])
    q = search_string.strip().lower()
    return {
        "statusCode": 200,
        "result": [
            {"id": i["id"], "value": i["id"], "label": i.get(label_key, str(i["id"]))}
            for i in items
            if not q or any(q in str(v).lower() for v in i.values())
        ],
    }


def _get_item(collection: str, item_id: int):
    items = load_json(DATA_FILE).get(collection, [])
    item = next((i for i in items if i.get("id") == item_id), None)
    if not item:
        raise HTTPException(status_code=404, detail=f"{collection} item not found")
    return {"statusCode": 200, "result": item}


def _create_item(collection: str, payload: Dict[str, Any]):
    data = load_json(DATA_FILE)
    items = data.setdefault(collection, [])
    next_id = max((i.get("id", 0) for i in items), default=0) + 1
    record = {"id": next_id, "Active Status": True, "active": True, **payload}
    items.insert(0, record)
    save_json(DATA_FILE, data)
    return {"statusCode": 200, "message": "Record added successfully", "result": record}


def _update_item(collection: str, payload: Dict[str, Any]):
    data = load_json(DATA_FILE)
    items = data.get(collection, [])
    target_id = payload.get("id")
    for idx, i in enumerate(items):
        if i.get("id") == target_id:
            items[idx] = {**i, **payload}
            save_json(DATA_FILE, data)
            return {"statusCode": 200, "message": "Record updated successfully", "result": items[idx]}
    raise HTTPException(status_code=404, detail="Record not found")


def _delete_item(collection: str, item_id: int):
    data = load_json(DATA_FILE)
    data[collection] = [i for i in data.get(collection, []) if i.get("id") != item_id]
    save_json(DATA_FILE, data)
    return {"statusCode": 200, "message": "Record deleted successfully"}


# --- Organizations ---
@router.post("/organizations/organizationlist")
def list_organizations(payload: Dict[str, Any]):
    return _list_items("organizations", payload)


@router.get("/organizations/search/{search_string}")
def search_organizations(search_string: str):
    return _search_items("organizations", search_string, "Organization Name")


@router.get("/organizations/dropdown")
def dropdown_organizations():
    return _search_items("organizations", "", "Organization Name")


@router.get("/organizations/{org_id}")
def get_organization(org_id: int):
    return _get_item("organizations", org_id)


@router.post("/organizations")
def create_organization(payload: Dict[str, Any]):
    return _create_item("organizations", payload)


@router.put("/organizations")
def update_organization(payload: Dict[str, Any]):
    return _update_item("organizations", payload)


@router.delete("/organizations/{org_id}")
def delete_organization(org_id: int):
    return _delete_item("organizations", org_id)


# --- Units ---
@router.post("/units/unitlist")
def list_units(payload: Dict[str, Any]):
    return _list_items("units", payload)


@router.get("/units/search/{search_string}")
def search_units(search_string: str):
    return _search_items("units", search_string, "Unit Name")


@router.get("/units/{unit_id}")
def get_unit(unit_id: int):
    return _get_item("units", unit_id)


@router.post("/units")
def create_unit(payload: Dict[str, Any]):
    return _create_item("units", payload)


@router.put("/units")
def update_unit(payload: Dict[str, Any]):
    return _update_item("units", payload)


@router.delete("/units/{unit_id}")
def delete_unit(unit_id: int):
    return _delete_item("units", unit_id)


# --- Departments ---
@router.post("/departments/departmentlist")
def list_departments(payload: Dict[str, Any]):
    return _list_items("departments", payload)


@router.get("/departments/search/{search_string}")
def search_departments(search_string: str):
    return _search_items("departments", search_string, "Department Name")


@router.get("/departments/{dept_id}")
def get_department(dept_id: int):
    return _get_item("departments", dept_id)


@router.post("/departments")
def create_department(payload: Dict[str, Any]):
    return _create_item("departments", payload)


@router.put("/departments")
def update_department(payload: Dict[str, Any]):
    return _update_item("departments", payload)


@router.delete("/departments/{dept_id}")
def delete_department(dept_id: int):
    return _delete_item("departments", dept_id)


# --- Sub Departments ---
@router.post("/subdepartments/subdepartmentlist")
def list_subdepartments(payload: Dict[str, Any]):
    return _list_items("subdepartments", payload)


@router.get("/subdepartments/search/{search_string}")
def search_subdepartments(search_string: str):
    return _search_items("subdepartments", search_string, "Sub Department Name")


@router.get("/subdepartments/{sub_id}")
def get_subdepartment(sub_id: int):
    return _get_item("subdepartments", sub_id)


@router.post("/subdepartments")
def create_subdepartment(payload: Dict[str, Any]):
    return _create_item("subdepartments", payload)


@router.put("/subdepartments")
def update_subdepartment(payload: Dict[str, Any]):
    return _update_item("subdepartments", payload)


@router.delete("/subdepartments/{sub_id}")
def delete_subdepartment(sub_id: int):
    return _delete_item("subdepartments", sub_id)


# --- Blocks ---
@router.post("/blocks/blocklist")
def list_blocks(payload: Dict[str, Any]):
    return _list_items("blocks", payload)


@router.get("/blocks/search/{search_string}")
def search_blocks(search_string: str):
    return _search_items("blocks", search_string, "Block Name")


@router.get("/blocks/dropdown/{unit_id}")
def dropdown_blocks(unit_id: int):
    items = load_json(DATA_FILE).get("blocks", [])
    filtered = [b for b in items if b.get("unitId") == unit_id] or items
    return {
        "statusCode": 200,
        "result": [{"id": b["id"], "value": b["id"], "label": b["Block Name"]} for b in filtered],
    }


@router.get("/blocks/{block_id}")
def get_block(block_id: int):
    return _get_item("blocks", block_id)


@router.post("/blocks")
def create_block(payload: Dict[str, Any]):
    return _create_item("blocks", payload)


@router.put("/blocks")
def update_block(payload: Dict[str, Any]):
    return _update_item("blocks", payload)


@router.delete("/blocks")
def delete_block(blockId: int = Query(...), unitId: Optional[int] = Query(default=None)):
    return _delete_item("blocks", blockId)


# --- Floors ---
@router.post("/floors/floorlist")
def list_floors(payload: Dict[str, Any]):
    return _list_items("floors", payload)


@router.get("/floors/search/{search_string}")
def search_floors(search_string: str):
    return _search_items("floors", search_string, "Floor Name")


@router.get("/floors/dropdown/{unit_id}/{block_id}")
def dropdown_floors(unit_id: int, block_id: int):
    items = load_json(DATA_FILE).get("floors", [])
    filtered = [
        f for f in items if f.get("unitId") == unit_id and f.get("blockId") == block_id
    ] or items
    return {
        "statusCode": 200,
        "result": [{"id": f["id"], "value": f["id"], "label": f["Floor Name"]} for f in filtered],
    }


@router.get("/floors/{floor_id}")
def get_floor(floor_id: int):
    return _get_item("floors", floor_id)


@router.post("/floors")
def create_floor(payload: Dict[str, Any]):
    return _create_item("floors", payload)


@router.put("/floors")
def update_floor(payload: Dict[str, Any]):
    return _update_item("floors", payload)


@router.delete("/floors")
def delete_floor(
    floorId: int = Query(...),
    blockId: Optional[int] = Query(default=None),
    unitId: Optional[int] = Query(default=None),
):
    return _delete_item("floors", floorId)


# --- Employees (EmployeeList.js expects JSON-encoded strings in result[]) ---
import json as _json


@router.post("/employees/employeelistwithunit")
def list_employees_with_unit(payload: Dict[str, Any] = {}):
    items = load_json("masters_all.json").get("employees", [])
    q = (payload.get("searchString") or "").strip().lower()
    if q:
        items = [i for i in items if any(q in str(v).lower() for v in i.values())]
    page = int(payload.get("page", 0))
    size = int(payload.get("size", 10))
    start = page * size
    paged = items[start : start + size]
    return {
        "statusCode": 200,
        "count": len(items),
        "result": [_json.dumps(emp) for emp in paged],
        "actions": ["Edit", "Delete"],
    }


@router.get("/employees/searchEmployeeForUser/{search_string}")
def search_employee_for_user(search_string: str):
    items = load_json("masters_all.json").get("employees", [])
    q = search_string.strip().lower()
    return {
        "statusCode": 200,
        "result": [
            {
                "id": e["id"],
                "value": e["id"],
                "label": f"{e.get('Employee Code', '')} | {e.get('Employee Name', '')}",
                "employeeName": e.get("Employee Name", ""),
            }
            for e in items
            if not q
            or q in e.get("Employee Name", "").lower()
            or q in e.get("Employee Code", "").lower()
        ],
    }
