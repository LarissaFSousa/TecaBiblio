import pytest
from fastapi import status
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app import app
from database import Base, get_session


@pytest.fixture
def client(tmp_path):
    database_path = tmp_path / 'teste.db'
    test_engine = create_engine(
        f'sqlite:///{database_path}',
        connect_args={'check_same_thread': False},
    )
    TestSessionLocal = sessionmaker(
        bind=test_engine,
        autoflush=False,
        autocommit=False,
    )
    Base.metadata.create_all(bind=test_engine)

    def override_get_session():
        with TestSessionLocal() as session:
            yield session

    app.dependency_overrides[get_session] = override_get_session

    try:
        with TestClient(app) as test_client:
            yield test_client
    finally:
        app.dependency_overrides.clear()
        Base.metadata.drop_all(bind=test_engine)
        test_engine.dispose()


def test_read_root(client):
    response = client.get('/')

    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {'message': 'Olá, mundo!'}


def test_livros_crud(client):
    livro = {
        'titulo': 'Dom Casmurro',
        'autor': 'Machado de Assis',
        'isbn': '978-85-359-0277-5',
        'ano_publicacao': 1899,
    }

    response = client.post('/livros/', json=livro)
    assert response.status_code == status.HTTP_201_CREATED
    livro_criado = response.json()
    assert livro_criado == {'id': 1, **livro}

    response = client.get('/livros/')
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {'livros': [livro_criado]}

    response = client.get('/livros/1')
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == livro_criado

    livro_atualizado = {**livro, 'titulo': 'Quincas Borba'}
    response = client.put('/livros/1', json=livro_atualizado)
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {'id': 1, **livro_atualizado}

    response = client.delete('/livros/1')
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {'message': 'Livro deletado'}
    assert client.get('/livros/1').status_code == status.HTTP_404_NOT_FOUND
