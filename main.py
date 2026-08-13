from fastapi import FastAPI
from app.response import handle_exception
from database import engine, Base
from app.routers.student_routers import router as student_router

app = FastAPI()

handle_exception(app)

Base.metadata.create_all(bind=engine)

app.include_router(student_router)