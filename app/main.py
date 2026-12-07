
from fastapi import FastAPI

from app.routes import company
from app.routes import department
from app.routes import role
from app.routes import employee
from app.routes.user import router as user_router
from app.routes.auth import router as auth_router
app = FastAPI(
    title="Employee Management System",
    description="Employee Management REST API",
    version="1.0.0"
)


# Register Company Routes
app.include_router(auth_router)
app.include_router(user_router)
app.include_router(employee.router)
app.include_router(company.router)
app.include_router(department.router)
app.include_router(role.router)

@app.get("/")
def home():
    return {
        "message": "Welcome to Employee Management System"
    }
