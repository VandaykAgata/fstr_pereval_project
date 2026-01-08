import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Загружаем переменные из .env
load_dotenv()

# Формируем строку подключения для PostgreSQL
DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    DB_HOST = os.getenv("FSTR_DB_HOST", "localhost")
    DB_PORT = os.getenv("FSTR_DB_PORT", "5432")
    DB_USER = os.getenv("FSTR_LOGIN", "postgres")
    DB_PASS = os.getenv("FSTR_PASS", "Keshka19071993")
    DB_NAME = os.getenv("FSTR_DB_NAME", "Sprint_base")
    DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
# Фикс для Render (они иногда пишут postgres:// вместо postgresql://)
if DATABASE_URL and DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1)

# Создаем движок подключения
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Помощник для получения сессии базы данных в API
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

