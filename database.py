from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

DATABASE_URL =  "sqlite:///./cursos.db"

bd = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False} # necessário só para SQLite
)

# Fábrica de sessões - cada requisição abrirá uma sessão
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=bd)

# Base para os modelos ORM
Base = declarative_base()

# Função geradora de sessão (usada via Depends no FasAPI)
def get_db():
    db = SessionLocal()
    try:
        yield db    # entrega a sessão para a rota
    finally:
        db.close()  # sempre fecha ao terminar a sessão

