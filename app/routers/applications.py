from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import Literal

from app.database import getdb
from app.models.application import Application
from app.models.job import Job
from app.models.user import User
from app.schemas.application import ApplicationResponse, ApplicationStatusUpdate
from app.utils.dependencies import require_roles, current_user


Application_router = APIRouter(prefix="/application", tags=["Applications"])



@Application_router.post("/", response_model= ApplicationResponse)
def apply_job(
    job_id : int,
    db: Session = Depends(getdb),
    current_user : User = Depends(require_roles("candidate"))
):

    job = db.query(Job).filter(Job.id == job_id).first()

    if job is None:
        raise HTTPException(status_code= 404, detail= f"No job found of id {job_id}")

    existing_user = db.query(Application).filter(Application.job_id == job_id, 
                                                 Application.candidate_id == current_user.id ).first()

    if existing_user:
        raise HTTPException(status_code=409, detail="You have already applied for this job.")

    new_application = Application(job_id = job_id, candidate_id = current_user.id, job_role = job.title)

    db.add(new_application)
    db.commit()
    db.refresh(new_application)

    return new_application



@Application_router.get("/my", response_model= list[ApplicationResponse])
def view_applied_jobs(db: Session = Depends(getdb), 
                      current_user : User = Depends(require_roles("candidate"))
                      ):

    applied_jobs = db.query(Application).filter(Application.candidate_id == current_user.id).all()

    if not applied_jobs:
        raise HTTPException(status_code= 404, detail= "No jobs applied by you")

    return applied_jobs



@Application_router.get("/employer", response_model=list[ApplicationResponse])
def employer_applications(
    db: Session = Depends(getdb),
    current_user: User = Depends(require_roles("employer"))
):

    applications = db.query(Application).join(Job).filter(
        Job.employer_id == current_user.id
    ).all()

    return applications



@Application_router.patch("/{application_id}/status")
def update_application_status(
    application_id: int,
    request: ApplicationStatusUpdate,
    db: Session = Depends(getdb),
    current_user: User = Depends(require_roles("employer"))
):

    if request.status not in ["accepted", "rejected"]:
        raise HTTPException(
            status_code=400,
            detail="Status must be accepted or rejected"
        )

    application = db.query(Application).join(Job).filter(
        Application.id == application_id,
        Job.employer_id == current_user.id
    ).first()

    if application is None:
        raise HTTPException(
            status_code=404,
            detail="Application not found"
        )

    application.status = request.status

    db.commit()
    db.refresh(application)

    return {
        "message": "Application status updated",
        "status": application.status
    }