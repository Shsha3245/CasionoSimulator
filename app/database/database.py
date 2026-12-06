from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "sqlite:///./casino.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread":False}
)

SessionLocal = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

#engine alchemy veritabanı arasındaki bağlantıyı yönetir
#sessionlocal veritabanı işlemleri için session üretir
#databseurl hangi veritabanına bağlanacağımızı belirtir