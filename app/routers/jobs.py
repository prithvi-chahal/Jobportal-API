from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import getdb
from app.models.job import Job
from app.schemas.job import JobCreate, JobResponse
from app.models.user import User
from app.utils.dependencies import current_user, require_roles

router = APIRouter(
    prefix="/jobs",
    tags=["Jobs"]
)




@router.post("/", response_model=JobResponse)
def create_job(
    request: JobCreate,
    db: Session = Depends(getdb),
    current_user: User = Depends(require_roles("employer"))
):

    new_job = Job(
        title=request.title,
        description=request.description,
        location=request.location,
        salary=request.salary,
        employer_id=current_user.id
    )

    db.add(new_job)
    db.commit()
    db.refresh(new_job)

    return new_job




@router.get("/", response_model=list[JobResponse])
def get_jobs(db: Session = Depends(getdb)):

    jobs = db.query(Job).all()

    return jobs



@router.get("/search", response_model=list[JobResponse])
def search_jobs(
    title: str | None = None,
    location: str | None = None,
    page: int = 1,
    limit: int = 10,
    db: Session = Depends(getdb)
):

    if page < 1:
        raise HTTPException(
            status_code=400,
            detail="Page must be greater than 0"
        )

    if limit < 1 or limit > 100:
        raise HTTPException(
            status_code=400,
            detail="Limit must be between 1 and 100"
        )

    query = db.query(Job)

    if title:
        query = query.filter(
            Job.title.ilike(f"%{title}%")
        )

    if location:
        query = query.filter(
            Job.location.ilike(f"%{location}%")
        )

    skip = (page - 1) * limit

    jobs = query.offset(skip).limit(limit).all()

    return jobs    




@router.put("/{job_id}", response_model= JobResponse)
def update_job(
    job_id : int,
    request: JobCreate,
    db: Session = Depends(getdb),
    current_user: User = Depends(require_roles("employer"))
):

    job = db.query(Job).filter(Job.id == job_id, Job.employer_id == current_user.id ).first()

    if job is None:
        raise HTTPException(status_code = 404, detail= "Job not found")


    job.title = request.title
    job.description = request.description
    job.location = request.location
    job.salary = request.salary


    db.commit()
    db.refresh(job)

    return job