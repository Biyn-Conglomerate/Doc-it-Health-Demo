from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import billing, ipd, masters, masters_crud, masters_generic, opd, reports, user_service

app = FastAPI(
    title="DocItHealth Demo Backend",
    version="0.1.0",
    description="Incremental FastAPI backend serving JSON demo data for DocItHealth Frontend.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(user_service.router)
app.include_router(masters_generic.user_mgmt_router)
app.include_router(masters.router)
app.include_router(masters_crud.router)
app.include_router(masters_generic.router)
app.include_router(masters_generic.lims_router)
app.include_router(opd.router)
app.include_router(ipd.router)
app.include_router(billing.router)
app.include_router(reports.router)


@app.get("/health")
def health():
    return {"status": "ok", "service": "docithealth-backend"}
