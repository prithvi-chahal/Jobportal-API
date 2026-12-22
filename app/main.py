from fastapi import FastAPI
from app.database import engine, Base
from app.models import User, Job, Application
from app.routers.auth import router as auth_router
from app.routers.jobs import router as job_router
from app.routers.applications import Application_router

Base.metadata.create_all(bind = engine)

app = FastAPI()

app.include_router(auth_router)
app.include_router(job_router)
app.include_router(Application_router)

@app.get("/")
def home():
    return{
        "Msg" : "Job portal API is running"
    }