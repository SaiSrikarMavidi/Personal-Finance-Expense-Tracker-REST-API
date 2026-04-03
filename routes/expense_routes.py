from fastapi import APIRouter, Depends
from schemas import ExpenseCreate
from services.expense_service import create_expense, get_expenses
from auth import get_current_user

router = APIRouter()

@router.post("/expenses")
async def add_expense(expense: ExpenseCreate, user: str = Depends(get_current_user)):
    return create_expense(expense, user_id=user)

@router.get("/expenses")
async def list_expenses(category: str = None, skip: int = 0, limit: int = 10,
                        user: str = Depends(get_current_user)):
    return get_expenses(user_id=user, category=category, skip=skip, limit=limit)