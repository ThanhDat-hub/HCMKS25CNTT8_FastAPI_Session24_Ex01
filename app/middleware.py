from fastapi import Request
from fastapi.responses import JSONResponse
from app.models import UserRole


ROLE_PERMISSIONS = {
    "/api/v1/salary/modify": [
        UserRole.ADMIN,
        UserRole.HR
    ],
    "/api/v1/system/settings": [
        UserRole.ADMIN
    ],
    "/api/v1/profile": [
        UserRole.ADMIN,
        UserRole.HR,
        UserRole.STAFF
    ]
}


async def authorization_middleware(request: Request, call_next):
    path = request.url.path

    if path in ROLE_PERMISSIONS:
        role = request.headers.get("X-User-Role")

        if role not in [item.value for item in ROLE_PERMISSIONS[path]]:
            return JSONResponse(
                status_code=403,
                content={"error": "Permission Denied"}
            )

    return await call_next(request)