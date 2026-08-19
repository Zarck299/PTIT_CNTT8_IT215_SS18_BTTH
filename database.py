from sqlalchemy.orm import Session, declarative_base, sessionmaker
from sqlalchemy import create_engine
DB_URL = "mysql+pymysql://root:123456@localhost:3306/ss18"

engine = create_engine(DB_URL)
SessionLocal = sessionmaker(
    autoflush= False,
    autocommit= False,
    bind= engine
)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()