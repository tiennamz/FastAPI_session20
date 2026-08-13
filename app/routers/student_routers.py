from app.services.student_services import get_all_student_services, create_new_student_services, get_all_student_by_id_services, update_student_service
from fastapi import status, Depends, APIRouter, Request
from app.response import create_response, CustomeHTTPException
from sqlalchemy.orm import Session
from database import get_db
from app.schemas.student_schemas import CreateStudent, UpdateStudent


router = APIRouter(prefix='/students', tags=['Students'])

@router.get('/')
def get_all_students(request: Request, db: Session = Depends(get_db)):
    students = get_all_student_services(db)
    
    return create_response(
        request,
        status.HTTP_200_OK,
        'Success',
        students
    )
    
@router.post('/', status_code=status.HTTP_201_CREATED)
def create_new_student(request: Request, new_stu: CreateStudent, db: Session = Depends(get_db)):
    stu = create_new_student_services(new_stu, db)
    
    if stu =='Class not found':
        raise CustomeHTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            message='Not found',
            detail='Class not found'
        )
    elif stu == 'Email existed':
        raise CustomeHTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            message='Email existed',
            detail='Email existed'
        )
    elif stu == 'Code existed':
        raise CustomeHTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            message='Code existed',
            detail='Code existed'
        )
        

    return create_response(
            request,
            status.HTTP_200_OK,
            'Success',
            stu
        )
    
@router.get('/{id}')
def get_all_student_by_id(request: Request, id: int, db: Session = Depends(get_db)):
    student = get_all_student_by_id_services(id, db)
    
    if student == 'Student not found':
        raise CustomeHTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            message='Not found',
            detail='Student not found'
        )
        
    return create_response(
        request,
        status.HTTP_200_OK,
        'Success',
        student
    )
    

@router.put('/{id}')
def update_student(id: int, upd_stu: UpdateStudent, db: Session =Depends(get_db)):
    stu = update_student_service(id, upd_stu, db)
    
    if stu =='Class not found':
        raise CustomeHTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            message='Not found',
            detail='Class not found'
        )
    elif stu == 'Email existed':
        raise CustomeHTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            message='Email existed',
            detail='Email existed'
        )
    elif stu == 'Code existed':
        raise CustomeHTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            message='Code existed',
            detail='Code existed'
        )
    elif stu =='Class overload':
        raise CustomeHTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            message='Class overload',
            detail='Class overload'
        )
    elif stu == 'Student not found':
        raise CustomeHTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            message='Not found',
            detail='Student not found'
        )
    
    return stu