from fastapi import FastAPI

app = FastAPI(
    title="Employee Payroll Management System",
    description="A Production-Level Backend using FastAPI",
    version="1.0.0",
)


@app.get("/")
def home():
    return {
        "message": "Welcome to Employee Payroll Management System",
        "status": "Application Running Successfully"
    }