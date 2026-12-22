from pydantic import BaseModel, Field, ConfigDict

class JobCreate(BaseModel):

    title: str = Field(min_length=3, max_length=150)
    description: str = Field(min_length=5)
    location: str
    salary: int = Field(gt=0)

class JobResponse(BaseModel):

    id: int
    title: str
    description: str
    location: str
    salary: int
    employer_id: int

    model_config = ConfigDict(from_attributes=True)