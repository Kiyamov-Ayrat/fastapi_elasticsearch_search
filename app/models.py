from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.dialects.postgresql import ARRAY
from sqlalchemy import String
from datetime import datetime

class Base(DeclarativeBase):
    pass

class Documents(Base):
    __tablename__ = "documents"
    id: Mapped[str] = mapped_column(primary_key=True)
    text: Mapped[str] = mapped_column()
    rubrics: Mapped[list] = mapped_column(ARRAY(String))
    created_date: Mapped[datetime] = mapped_column()


