from sqlalchemy import Column, Integer, String
from database import Base
from sqlalchemy.orm import relationship

class CLassroomModel(Base):
    __tablename__ = 'classrooms'
    id = Column(Integer, primary_key=True)
    class_code = Column(String(50), nullable=False, unique=True)
    class_name = Column(String(100), nullable=False, unique=True)
    max_students = Column(Integer, nullable=False)
    status = Column(String(50), nullable=False)
    
    students = relationship(
            'StudentModel',
            back_populates='classroom'
        )

