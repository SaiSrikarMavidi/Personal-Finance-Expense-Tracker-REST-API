from database import SessionLocal
from models import Expense

def create_expense(data, user_id):
    db = SessionLocal()
    exp = Expense(**data.dict(), owner_id=user_id)
    db.add(exp)
    db.commit()
    db.refresh(exp)
    return {
    "id": exp.id,
    "amount": exp.amount,
    "category": exp.category,
    "description": exp.description
}

def get_expenses(user_id, category=None, skip=0, limit=10):
    db = SessionLocal()
    query = db.query(Expense).filter(Expense.owner_id == user_id)

    if category:
        query = query.filter(Expense.category == category)

    return query.offset(skip).limit(limit).all()