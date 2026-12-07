from sqlalchemy import Integer, Text
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class Livro(Base):
    __tablename__ = 'livros'
    __table_args__ = {'sqlite_autoincrement': True}

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
    )
    titulo: Mapped[str] = mapped_column(Text, nullable=False)
    autor: Mapped[str] = mapped_column(Text, nullable=False)
    isbn: Mapped[str] = mapped_column(Text, nullable=False)
    ano_publicacao: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )