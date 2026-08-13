from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker


DB_URL = 'mysql+pymysql://root:tiennamz@localhost/student_db'

Base = declarative_base()

engine = create_engine(DB_URL)

LocalSeesion = sessionmaker(
    bind=engine,
    autoflush=False,
    expire_on_commit=False
)

def get_db():
    db  = LocalSeesion()
    try: 
        yield db
    finally:
        db.close()
    