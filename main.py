from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.middleware import authorization_middleware

app = FastAPI(
    title="MegaMart ERP Security API"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://internal.megamart.com"
    ],
    allow_methods=[
        "GET",
        "POST"
    ],
    allow_headers=[
        "Content-Type",
        "X-User-Role"
    ]
)

app.middleware("http")(authorization_middleware)

@app.get("/api/v1/salary/modify")
async def modify_salary():
    return {
        "message": "Salary modification access granted"
    }

@app.get("/api/v1/system/settings")
async def system_settings():
    return {
        "message": "System settings access granted"
    }

@app.get("/api/v1/profile")
async def profile():
    return {
        "message": "Profile access granted"
    }