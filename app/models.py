from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

class Base(DeclarativeBase):
    pass

class Documents(Base):
    __tablename__ = "documents"
    id: Mapped[str] = mapped_column(primary_key=True)
    text: Mapped[str] = mapped_column()
    rubrics: Mapped[str] = mapped_column()
    created_date: Mapped[str] = mapped_column()


