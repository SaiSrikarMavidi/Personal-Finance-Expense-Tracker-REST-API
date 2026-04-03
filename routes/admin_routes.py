from fastapi import APIRouter, Depends
from auth import require_admin

router = APIRouter()

@router.get("/admin")
def admin_dashboard(user: str = Depends(require_admin)):
    return {"message": "Welcome Admin"}