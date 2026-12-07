import re
from http import HTTPStatus
from urllib.parse import unquote

from fastapi import Depends, FastAPI, HTTPException
from fastapi.responses import JSONResponse
from sqlalchemy import select
from sqlalchemy.orm import Session
from starlette.responses import Response

from database import get_session
from models import Livro
from schemas import (
    LivroList,
    LivroPublic,
    LivroSchema,
    Message,
)

app = FastAPI()


@app.middleware("http")
async def waf(request, call_next):
    conteudo = unquote(
        request.url.path + "?" + request.url.query
    ).lower()

    ataques = [
        r"union\s+select",
        r"or\s+1\s*=\s*1",
        r"<script",
        r"javascript:",
        r"\.\./",
        r"onerror\s*=",
    ]

    for ataque in ataques:
        if re.search(ataque, conteudo):
            return JSONResponse(
                status_code=403,
                content={
                    "erro": "Requisição bloqueada pelo WAF"
                }
            )

    return await call_next(request)


# DLP - Data Loss Prevention

@app.middleware("http")
async def dlp(request, call_next):
    response = await call_next(request)

    # Capturar o conteúdo da resposta
    body = b""

    async for chunk in response.body_iterator:
        body += chunk

    conteudo = body.decode("utf-8", errors="ignore")

    # Identificar possíveis CPFs
    padrao_cpf = r"\b\d{3}\.?\d{3}\.?\d{3}-?\d{2}\b"

    if re.search(padrao_cpf, conteudo):
        return JSONResponse(
            status_code=403,
            content={
                "erro": "Resposta bloqueada pelo DLP",
                "motivo": "Possível exposição de dado pessoal."
            }
        )

    # Devolver resposta normalmente
    headers = {
        chave: valor
        for chave, valor in response.headers.items()
        if chave.lower() not in {
            "content-length",
            "content-encoding",
            "transfer-encoding"
        }
    }

    return Response(
        content=body,
        status_code=response.status_code,
        headers=headers,
        media_type=response.media_type
    )


@app.get('/', status_code=HTTPStatus.OK, response_model=Message)
def read_root():
    return Message(message='Olá, mundo!')


# Cadastrar livro
@app.post(
    '/livros/',
    status_code=HTTPStatus.CREATED,
    response_model=LivroPublic,
)
def create_livro(livro: LivroSchema, session: Session = Depends(get_session)):
    db_livro = Livro(**livro.model_dump())
    session.add(db_livro)
    session.commit()
    session.refresh(db_livro)
    return db_livro


# Listar livros
@app.get('/livros/', response_model=LivroList)
def read_livros(session: Session = Depends(get_session)):
    livros = session.scalars(select(Livro)).all()
    return LivroList(livros=livros)


# Consultar livro por ID
@app.get('/livros/{livro_id}', response_model=LivroPublic)
def read_livro(livro_id: int, session: Session = Depends(get_session)):
    livro = session.get(Livro, livro_id)
    if livro is None:
        raise HTTPException(
            status_code=HTTPStatus.NOT_FOUND,
            detail='Livro não encontrado',
        )

    return livro


# Atualizar livro
@app.put('/livros/{livro_id}', response_model=LivroPublic)
def update_livro(
    livro_id: int,
    livro: LivroSchema,
    session: Session = Depends(get_session),
):
    db_livro = session.get(Livro, livro_id)
    if db_livro is None:
        raise HTTPException(
            status_code=HTTPStatus.NOT_FOUND,
            detail='Livro não encontrado',
        )

    for campo, valor in livro.model_dump().items():
        setattr(db_livro, campo, valor)
    session.commit()
    session.refresh(db_livro)
    return db_livro


# Deletar livro
@app.delete('/livros/{livro_id}', response_model=Message)
def delete_livro(livro_id: int, session: Session = Depends(get_session)):
    livro = session.get(Livro, livro_id)
    if livro is None:
        raise HTTPException(
            status_code=HTTPStatus.NOT_FOUND,
            detail='Livro não encontrado',
        )

    session.delete(livro)
    session.commit()
    return Message(message='Livro deletado')
