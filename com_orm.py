
import os
from dotenv import load_dotenv

from sqlalchemy import create_engine, ForeignKey, String, Integer, select
from sqlalchemy.engine import URL
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    mapped_column,
    relationship,
    Session,
    joinedload
)

# Carregar variáveis do arquivo .env
load_dotenv()


# Conexão com o banco de dados
url = URL.create(
    "mysql+mysqlconnector",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("DB_NAME")
)

engine = create_engine(url, echo=True)


# Classe base das entidades
class Base(DeclarativeBase):
    pass


# Entidade Autor
class Autor(Base):
    __tablename__ = "autores"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    nome: Mapped[str] = mapped_column(
        String(120),
        nullable=False
    )

    nacionalidade: Mapped[str | None] = mapped_column(
        String(80)
    )

    livros: Mapped[list["Livro"]] = relationship(
        back_populates="autor"
    )


# Entidade Livro
class Livro(Base):
    __tablename__ = "livros"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    titulo: Mapped[str] = mapped_column(
        String(180),
        nullable=False
    )

    ano: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    autor_id: Mapped[int] = mapped_column(
        ForeignKey("autores.id"),
        nullable=False
    )

    autor: Mapped["Autor"] = relationship(
        back_populates="livros"
    )


# Inserção vinculada de objetos
with Session(engine) as session:

    novo_autor = Autor(
        nome="Clarice Lispector",
        nacionalidade="Brasileira"
    )

    novo_livro = Livro(
        titulo="A Hora da Estrela",
        ano=1977,
        autor=novo_autor
    )

    session.add(novo_autor)

    session.commit()

    print("Autor e livro cadastrados com sucesso!")

    # Consulta utilizando Eager Loading
    consulta = select(Livro).options(
        joinedload(Livro.autor)
    )

    livros = session.scalars(consulta).all()

    print("\n--- Livros cadastrados ---")

    for livro in livros:
        print(f"Título: {livro.titulo}")
        print(f"Ano: {livro.ano}")
        print(f"Autor: {livro.autor.nome}")
        print("-------------------------")