from pydantic import BaseModel, ConfigDict


class Message(BaseModel):
    message: str


class LivroSchema(BaseModel):
    titulo: str
    autor: str
    isbn: str
    ano_publicacao: int


class LivroPublic(LivroSchema):
    model_config = ConfigDict(from_attributes=True)

    id: int


class LivroDB(LivroPublic):
    pass


class LivroList(BaseModel):
    livros: list[LivroPublic]
