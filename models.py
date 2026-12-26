import os

from sqlalchemy import (
    URL,
    Boolean,
    CheckConstraint,
    Column,
    Date,
    ForeignKey,
    Integer,
    SmallInteger,
    Text,
    create_engine,
)
from sqlalchemy.orm import DeclarativeBase, relationship


class Base(DeclarativeBase):
    pass


class Specialty(Base):
    __tablename__ = "specs"

    spec = Column(Text, primary_key=True)
    faculty = Column("facult", Text, nullable=False)
    number_of_sfp = Column(
        "numberofsfp",
        SmallInteger,
        CheckConstraint("numberofsfp >= 0"),
        nullable=False,
    )
    number_of_pay = Column(
        "numberofpay",
        SmallInteger,
        CheckConstraint("numberofpay >= 0"),
        nullable=False,
    )

    students = relationship("Student", back_populates="specialty")


class Student(Base):
    __tablename__ = "studs"

    stood_book = Column(
        "stoodbook", SmallInteger, primary_key=True, autoincrement=False
    )
    last_name = Column("lastname", Text, nullable=False)
    first_name = Column("firstname", Text, nullable=False)
    middle_name = Column("middlename", Text)
    birthday = Column(
        Date,
        CheckConstraint("birthday > '1900-01-01' AND birthday < CURRENT_DATE"),
    )
    budget = Column(Boolean, nullable=False)
    spec = Column(Text, ForeignKey("specs.spec"), nullable=False)

    specialty = relationship("Specialty", back_populates="students")
    scholarship = relationship(
        "Scholarship", back_populates="student", uselist=False
    )


class Scholarship(Base):
    __tablename__ = "stipuha"

    stood_book = Column(
        "stoodbook",
        SmallInteger,
        ForeignKey("studs.stoodbook"),
        primary_key=True,
    )
    amount = Column(
        "stipuha",
        Integer,
        CheckConstraint("stipuha >= 0"),
        nullable=False,
        server_default="0",
    )

    student = relationship("Student", back_populates="scholarship")


if __name__ == "__main__":
    url = os.getenv("DATABASE_URL") or URL.create(
        "postgresql+psycopg",
        username="deadEmo228",
        host="127.0.0.1",
        port=5432,
        database="amigo",
    )
    engine = create_engine(url)
    Base.metadata.create_all(engine)
