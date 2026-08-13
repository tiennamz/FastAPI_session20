from sqlalchemy import Column, Integer, String, ForeignKey
from database import Base
from sqlalchemy.orm import relationship

class StudentModel(Base):
    __tablename__ = 'students'
    id = Column(Integer, primary_key=True)
    student_code = Column(String(50), nullable=False, unique=True)
    full_name = Column(String(100), nullable=False)
    email = Column(String(50), nullable=False, unique=True)
    age = Column(Integer, nullable=False)
    gender = Column(String(50), nullable=False)
    class_id = Column(Integer, ForeignKey('classrooms.id'))
    
    classroom = relationship(
        'CLassroomModel',
        back_populates='students'
    )
