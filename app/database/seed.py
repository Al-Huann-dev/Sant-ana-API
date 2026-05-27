from sqlalchemy.orm import Session

from app.models.estoque import Estoque

def popular_banco(db: Session):

    produto_existe = db.query(Estoque).first()

    if produto_existe:
        return

    produtos_mock = [

        Estoque(
            nome_produto="Arroz",
            quantidade_atual=50,
            quantidade_minima=10
        ),

        Estoque(
            nome_produto="Feijao",
            quantidade_atual=30,
            quantidade_minima=5
        ),

        Estoque(
            nome_produto="Leite",
            quantidade_atual=20,
            quantidade_minima=8
        )

    ]

    db.add_all(produtos_mock)

    db.commit()

    print("Banco populado com mocks.")