from fastapi import APIRouter, Depends
from auth import get_current_user
from services.analytics_service import get_summary, monthly_summary

router = APIRouter()

@router.get("/analytics")
def analytics(user: str = Depends(get_current_user)):
    return get_summary(user)

@router.get("/analytics/monthly")
def monthly(user: str = Depends(get_current_user)):
    return monthly_summary(user)