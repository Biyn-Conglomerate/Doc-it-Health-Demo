from fastapi import APIRouter, HTTPException, Response
from pydantic import BaseModel

from app.data_store import load_json

router = APIRouter(prefix="/api/user-service", tags=["User Service & Dashboard"])


class LoginRequest(BaseModel):
    username: str
    password: str


@router.post("/auth/login")
def login(payload: LoginRequest):
    users = load_json("users.json")
    matched = next(
        (
            u
            for u in users
            if u["username"].lower() == payload.username.strip().lower()
            and u["password"] == payload.password
        ),
        None,
    )
    if not matched:
        raise HTTPException(status_code=401, detail="Invalid Username or Password")

    return {
        "statusCode": 200,
        "message": "Login successful",
        "result": {
            "token": f"Bearer demo-token-{matched['userId']}",
            "userId": matched["userId"],
            "username": matched["username"],
            "role": matched["role"],
            "fullName": matched["fullName"],
            "email": matched["email"],
            "unitId": matched["unitId"],
            "unitName": matched["unitName"],
            "units": matched.get("units", []),
        },
    }


@router.get("/auth/logout")
def logout():
    return {"statusCode": 200, "message": "Logged out successfully"}


@router.get("/functionality/getDrawerMenu")
def get_drawer_menu():
    menu = load_json("sidebar_menu.json")
    return {
        "statusCode": 200,
        "message": "Drawer menu loaded",
        "result": menu["result"],
        "components": menu.get("components", []),
    }


ICON_COLORS = {
    "dashboard": "#0B83A5",
    "opd": "#10B981",
    "appointment": "#6366F1",
    "ipd": "#F59E0B",
    "billing": "#EC4899",
    "lims": "#8B5CF6",
    "pharmacy": "#14B8A6",
    "masters": "#64748B",
    "reports": "#3B82F6",
}


@router.get("/file/{file_path:path}")
def get_sidebar_icon(file_path: str):
    key = file_path.rsplit("/", 1)[-1].replace(".svg", "").lower()
    color = ICON_COLORS.get(key, "#0B83A5")
    letter = (key[:1] or "D").upper()
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24">'
        f'<rect width="24" height="24" rx="6" fill="{color}"/>'
        f'<text x="12" y="16" text-anchor="middle" fill="#ffffff" '
        f'font-family="Arial, sans-serif" font-size="12" font-weight="bold">{letter}</text>'
        f"</svg>"
    )
    return Response(content=svg, media_type="image/svg+xml")


@router.get("/dashboard/getDashboardCount")
def get_dashboard_count():
    data = load_json("dashboard.json")
    return {"statusCode": 200, "result": data["counts"]}


@router.get("/dashboard/getPatientSurvey")
def get_patient_survey():
    data = load_json("dashboard.json")
    return {"statusCode": 200, "result": data["patientSurvey"]}


@router.get("/dashboard/getDoctorStatusList")
def get_doctor_status_list():
    data = load_json("dashboard.json")
    return {"statusCode": 200, "result": data["doctorStatusList"]}


@router.get("/dashboard/getCustomerSatisfactionCount")
def get_customer_satisfaction_count():
    data = load_json("dashboard.json")
    return {"statusCode": 200, "result": data["customerSatisfaction"]}


# --- User Management (/masters/usermanagement/employees/users) ---
import json as _json
from typing import Any, Dict

from app.data_store import save_json


def _user_row(u: Dict[str, Any], idx: int = 1) -> Dict[str, Any]:
    units = u.get("units") or [
        {"id": u.get("unitId", 1), "label": u.get("unitName", "DocItHealth Main Hospital")}
    ]
    return {
        "id": u["userId"],
        "srNo": idx,
        "EmployeeCode": f"EMP-{u['userId']:03d}",
        "EmployeeName": u.get("fullName", u["username"]),
        "username": u["username"],
        "email": u.get("email", ""),
        "roles": [{"id": u["userId"], "label": u.get("role", "Doctor")}],
        "units": [{"id": x.get("id", 1), "label": x.get("label", "")} for x in units],
        "departments": [{"id": 1, "label": "Cardiology" if u.get("role") == "Doctor" else "Administration"}],
        "active": u.get("active", True),
        "status": u.get("active", True),
    }


@router.post("/auth/userlist")
def list_users(payload: Dict[str, Any] = {}):
    users = load_json("users.json")
    q = (payload.get("searchString") or "").strip().lower()
    if q:
        users = [
            u
            for u in users
            if q in u.get("username", "").lower()
            or q in u.get("fullName", "").lower()
            or q in u.get("role", "").lower()
            or q in u.get("email", "").lower()
        ]
    page = int(payload.get("page", 0))
    size = int(payload.get("size", 10))
    start = page * size
    paged = users[start : start + size]
    return {
        "statusCode": 200,
        "count": len(users),
        "result": [_json.dumps(_user_row(u, start + i + 1)) for i, u in enumerate(paged)],
        "actions": ["Edit", "Delete"],
    }


@router.get("/auth/search/{search_string}")
def search_users(search_string: str):
    users = load_json("users.json")
    q = search_string.strip().lower()
    return {
        "statusCode": 200,
        "result": [
            {
                "id": u["userId"],
                "value": u["userId"],
                "label": f"{u['username']} | {u.get('fullName', '')}",
            }
            for u in users
            if not q
            or q in u.get("username", "").lower()
            or q in u.get("fullName", "").lower()
        ],
    }


@router.post("/auth/saveUser")
def save_user(payload: Dict[str, Any]):
    users = load_json("users.json")
    next_id = max((u.get("userId", 0) for u in users), default=0) + 1
    role_val = payload.get("role")
    role_label = (
        role_val.get("label", "Doctor") if isinstance(role_val, dict) else (role_val or "Doctor")
    )
    record = {
        "userId": next_id,
        "username": payload.get("userName", payload.get("username", f"user{next_id}")),
        "password": payload.get("password", "demo123"),
        "role": role_label,
        "fullName": payload.get("employeeName", payload.get("fullName", f"User {next_id}")),
        "email": payload.get("email", f"user{next_id}@docithealth.demo"),
        "unitId": 1,
        "unitName": "DocItHealth Main Hospital",
        "units": [{"id": 1, "value": 1, "label": "DocItHealth Main Hospital"}],
        "active": True,
    }
    users.insert(0, record)
    save_json("users.json", users)
    return {"statusCode": 200, "message": "User created successfully", "result": record}


@router.get("/auth/{user_id:int}")
def get_user_by_id(user_id: int):
    users = load_json("users.json")
    user = next((u for u in users if u.get("userId") == user_id), None)
    return {"statusCode": 200, "result": user}


@router.put("/auth/")
@router.put("/auth")
def update_user(payload: Dict[str, Any]):
    users = load_json("users.json")
    target_id = payload.get("id") or payload.get("userId")
    for idx, u in enumerate(users):
        if u.get("userId") == target_id:
            users[idx] = {**u, **payload}
            save_json("users.json", users)
            return {"statusCode": 200, "message": "User updated successfully", "result": users[idx]}
    return {"statusCode": 200, "message": "User updated", "result": payload}


@router.delete("/auth/{user_id:int}")
def delete_user(user_id: int):
    users = load_json("users.json")
    users = [u for u in users if u.get("userId") != user_id]
    save_json("users.json", users)
    return {"statusCode": 200, "message": "User deleted successfully"}


@router.get("/role/dropdown")
def get_roles_dropdown():
    roles = load_json("masters_all.json").get("roles", [])
    return {
        "statusCode": 200,
        "result": [{"id": r["id"], "value": r["id"], "label": r["Role Name"]} for r in roles],
    }


@router.get("/employees/employeedropdown/{department_id}/{unit_id}")
def get_employee_dropdown_user(department_id: int, unit_id: int):
    emps = load_json("masters_all.json").get("employees", [])
    return {
        "statusCode": 200,
        "result": [{"id": e["id"], "value": e["id"], "label": e["Employee Name"]} for e in emps],
    }


@router.post("/functionality/getassignedfunctionalities")
def get_assigned_functionalities(payload: Any = None):
    menu = load_json("sidebar_menu.json")
    return {"statusCode": 200, "result": menu.get("result", [])}


@router.get("/functionality/getFunctionalities/{role_id}")
def get_functionalities_for_role(role_id: int):
    data = load_json("role_functionalities.json")
    tree = data.get("byRole", {}).get(str(role_id)) or data.get("default", [])
    return {"statusCode": 200, "result": tree}


@router.post("/functionality/assignFunctionalityToRole")
def assign_functionality_to_role(payload: Dict[str, Any]):
    data = load_json("role_functionalities.json")
    role_id = str((payload.get("role") or {}).get("id", 1))
    data.setdefault("byRole", {})[role_id] = payload.get("functionalities", [])
    save_json("role_functionalities.json", data)
    return {
        "statusCode": 200,
        "message": "Functionalities assigned successfully",
        "body": {"message": "Functionalities assigned successfully"},
    }
