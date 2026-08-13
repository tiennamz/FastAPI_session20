from sqlalchemy.orm import Session, joinedload
from app.models.classroom_model import CLassroomModel
from app.models.student_model import StudentModel
from app.schemas.student_schemas import CreateStudent, UpdateStudent

def get_all_student_services(db: Session):
    students = db.query(StudentModel).options(
        joinedload(StudentModel.classroom)
    ).all()
    
    return students

def create_new_student_services(new_student: CreateStudent, db: Session):
    student = StudentModel(**new_student.model_dump())
    
    existed_classroom = db.query(CLassroomModel).filter(CLassroomModel.id == student.class_id).first()
    
    if not existed_classroom:
        return 'Class not found'
    
    existed_email = db.query(StudentModel).filter(StudentModel.email == student.email).first()
    
    if existed_email:
        return 'Email existed'
    
    existed_code = db.query(StudentModel).filter(StudentModel.student_code == student.student_code).first()
    
    if existed_code:
        return 'Code existed'
    
    db.add(student)
    db.commit()
    db.refresh(student)
    
    return student


def get_all_student_by_id_services(id: int, db: Session):
    student = db.query(StudentModel).options(
        joinedload(StudentModel.classroom)
    ).filter(StudentModel.id == id).first()
    
    if not student:
        return 'Student not found'
    
    return student

def update_student_service(id: int, upd_student: UpdateStudent, db: Session):
    student = db.query(StudentModel).options(
        joinedload(StudentModel.classroom)
    ).filter(StudentModel.id == id).first()
    
    if not student:
        return 'Student not found'
    
    for key, value in upd_student.model_dump(exclude_unset=True).items():
        setattr(student, key, value)
        
    existed_classroom = db.query(CLassroomModel).filter(CLassroomModel.id == student.class_id).first()
        
    if not existed_classroom:
        return 'Class not found'
    
    existed_email = db.query(StudentModel).filter(StudentModel.email == student.email, StudentModel.id != id).first()
        
    if existed_email:
        return 'Email existed'

    existed_code = db.query(StudentModel).filter(StudentModel.student_code == student.student_code, StudentModel.id != id).first()
        
    if existed_code:
        return 'Code existed'
    
    is_overload = db.query(CLassroomModel.max_students).filter(CLassroomModel.id == student.class_id).scalar() <= db.query(StudentModel).filter(StudentModel.class_id == student.class_id).count()
    
    if is_overload:
        return 'Class overload'
    
    db.commit()
    db.refresh(student)
    
    return student