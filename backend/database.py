from sqlalchemy import create_engine, Column, Integer, String, DateTime, Enum
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import sessionmaker
from datetime import datetime
import enum
from sqlalchemy.dialects.postgresql
import os
from dotenv import load_dotenv

Base = declarative_base()

class TodeStatusEnum(str, enum.Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"




class TodoDB(Base):
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    description = Column(String(1000), nullable=False)
    status = Column(Enum(TodeStatusEnum)default=TodeStatusEnum.PENDING)
    created_at = Column(DateTime, default=datetime.timezone.utc, nullable=False)
    update_at = Column(DateTime, default=datetime.timezone.utc, nullable=False)
    
    __table_args__ = (
        {'postgesql_using': 'btree'},
    )

POSTGRES_USER = os.getenv('POSTGRES_USER', 'postgres')
POSTGRES_PASSWORD = os.getenv('POSTGRES_PASSWORD', 'password')
POSTGRES_HOST = os.getenv('POSTGRES_HOST', 'localhost')
POSTGRES_PORT = os.getenv('POSTGRES_PORT', '5432')
POSTGRES_DB = os.getenv('POSTGRES_DB', 'todo_db')

# формируем URL для подключения
SQLALCHEMY_DATABASE_URL = (
    f"postgresql://{POSTGRES_USER}:{POSTGRES_PASSWORD}"
    f"@{POSTGRES_HOST}:{POSTGRES_PORT}/{POSTGRES_DB}"
)

# создаем движок с настройками для PostreSQL
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    pool_size=20 # размер пула соеденений
    max_overflow=30 # максимальное кол-во соединений сверх pool_size
    pool_pre_ping=True # проверять соединения перед использованием
    echo=True # включаем логирование SQL запросов (True - для разработки иначе False)    
)

Base.metadata.create_all(bind=engine)

SessionLocal = sessionmaker(
    autocommit = False,
    autoflush = False,
    bind=engine,
    expire_on_commit=False
)

def get_db():
    db = SessionLocal
    try:
        yield db
    except Exception:
        db.rollback()
        raise
    finally:
    db.close()