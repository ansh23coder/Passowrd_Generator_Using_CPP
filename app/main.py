from fastapi import FastAPI, HTTPException, Response
from app.generator import generate_password
from app.schemas import PasswordRequest, PasswordResponse

from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pathlib import Path

app = FastAPI(
    title="Password Generator",
    description="Secure and customizable password generator API",
    version="2.0.0"
)

BASE_DIR = Path(__file__).resolve().parent.parent

app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "static"),
    name="static"
)

@app.get("/")
def home():
    return FileResponse(BASE_DIR / "templates" / "index.html")


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/api/generate", response_model=PasswordResponse)
def create_password(request: PasswordRequest, response: Response):
    try:
        password = generate_password(**request.model_dump())

        response.headers["Cache-Control"] = "no-store"

        return PasswordResponse(
            password=password,
            length=len(password)
        )
    except ValueError as error:
        raise HTTPException(status_code=422, detail=str(error)) from error
    