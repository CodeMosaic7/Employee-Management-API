from fastapi import FastAPI
from app.routes import employee_route,auth_route
from app.database import engine,Base

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Employee Management", version="1.0.0")
app.include_router(auth_route.router, prefix="/api")
app.include_router(employee_route.router, prefix="/api")

@app.get("/")
def root():
    return {"message": "Employee API is running"}

