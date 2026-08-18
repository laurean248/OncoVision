from fastapi import FastAPI, Request, UploadFile, File, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

from backend.database import init_db
from backend.auth import create_user, authenticate_user
from backend.predict import predict_image

app = FastAPI()

init_db()

app.mount("/static", StaticFiles(directory="frontend/static"), name="static")
templates = Jinja2Templates(directory="frontend/templates")

@app.get("/", response_class=HTMLResponse)
def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

@app.get("/signup", response_class=HTMLResponse)
def signup_page(request: Request):
    return templates.TemplateResponse("signup.html", {"request": request})

@app.post("/signup")
def signup(email: str = Form(...), password: str = Form(...)):
    create_user(email, password)
    return {"message": "User created. Go to login."}

@app.post("/login", response_class=HTMLResponse)
def login(request: Request, email: str = Form(...), password: str = Form(...)):
    if authenticate_user(email, password):
        return templates.TemplateResponse("upload.html", {"request": request})
    return templates.TemplateResponse("login.html", {"request": request, "error": "Invalid credentials"})

@app.post("/predict", response_class=HTMLResponse)
async def predict(request: Request, file: UploadFile = File(...)):
    result = predict_image(file.file)
    return templates.TemplateResponse("result.html", {"request": request, "result": result})
