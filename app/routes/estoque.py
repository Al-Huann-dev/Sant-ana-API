from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.deps import get_db
from app.models.estoque import Estoque

router = APIRouter(
    prefix="/estoque",
    tags=["Estoque"]
)

@router.get("/")
def listar_estoque(db: Session = Depends(get_db)):

    produtos = db.query(Estoque).all()

    return produtos