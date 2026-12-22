from sqlalchemy import String, Text, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class Job(Base):
    __tablename__ = "jobs"

    id: Mapped[int] = mapped_column(primary_key= True, index = True)

    title: Mapped[str] = mapped_column(String(50), nullable= False)

    description: Mapped[str] = mapped_column(Text, nullable=False)

    location: Mapped[str] = mapped_column(String(100), nullable=False)

    salary: Mapped[int] = mapped_column(nullable=False)

    employer_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)