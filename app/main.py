from fastapi import FastAPI

from app.database.connection import SessionLocal, engine
from app.database.base import Base

from app.database.seed import popular_banco

from app.models import pessoa
from app.models import estoque
from app.models import registro

from app.routes.estoque import router as estoque_router

Base.metadata.create_all(bind=engine)

app = FastAPI()

db = SessionLocal()

popular_banco(db)

db.close()

# from app.routes.users import router as users_router

app = FastAPI(
    title="Minha API",
    version="1.0.0"
)

@app.get("/")
def home():
    return {"message": "API funcionando"}

app.include_router(estoque_router)