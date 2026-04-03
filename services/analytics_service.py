from database import SessionLocal
from models import Expense
from sqlalchemy import func

def get_summary(user_id):
    db = SessionLocal()

    total = db.query(func.sum(Expense.amount)).filter(
        Expense.owner_id == user_id
    ).scalar()

    category_data = db.query(
        Expense.category,
        func.sum(Expense.amount)
    ).filter(
        Expense.owner_id == user_id
    ).group_by(Expense.category).all()

    return {
        "total_spent": total or 0,
        "category_breakdown": [
            {"category": c, "amount": a} for c, a in category_data
        ]
    }


def monthly_summary(user_id):
    db = SessionLocal()

    data = db.query(
        func.month(Expense.id),
        func.sum(Expense.amount)
    ).filter(
        Expense.owner_id == user_id
    ).group_by(func.month(Expense.id)).all()

    return data