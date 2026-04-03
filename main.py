from fastapi import FastAPI
from database import Base, engine
from routes import auth_routes, expense_routes, analytics_routes, admin_routes
from fastapi.responses import JSONResponse
from fastapi import Request


app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(auth_routes.router)
app.include_router(expense_routes.router)

app.include_router(analytics_routes.router)

app.include_router(admin_routes.router)




@app.exception_handler(Exception)
def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={"error": "Something went wrong"}
    )