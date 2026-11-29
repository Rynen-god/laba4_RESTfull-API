from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from .routers import classrooms, teachers, students

app = FastAPI(
    title="SchoolAPI",
    description="REST API для управления школой",
    version="1.0.0"
)

app.include_router(classrooms.router)
app.include_router(teachers.router)
app.include_router(students.router)

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError
):
    return JSONResponse(
        status_code=400,
        content={
            "status": 400,
            "reason": str(exc)
        }
    )

@app.exception_handler(HTTPException)
async def http_exception_handler(
    request: Request,
    exc: HTTPException
):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "status": exc.status_code,
            "reason": exc.detail
        }
    )

@app.get("/")
def root():
    return {"message": "Добро пожаловать в SchoolAPI"}

@app.get("/health")
def health():
    return {"status": "OK"}