import pytest
from app import app, ALUNO

ALUNO_ID = "0488"   # 4 últimos dígitos da matrícula


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as c:
        yield c


def test_aluno_id():
    assert ALUNO == ALUNO_ID


def test_health(client):
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.get_json()["servico"] == f"aluno-{ALUNO_ID}-api"
    assert resp.headers["X-Aluno"] == ALUNO_ID


def test_put_sem_nome_retorna_400(client):
    resp = client.put("/clientes/99", json={"email": "teste@exemplo.com"})
    assert resp.status_code == 400
    assert resp.headers["X-Aluno"] == ALUNO_ID


def test_put_com_nome_retorna_200(client):
    resp = client.put("/clientes/99", json={"nome": "Cliente Simulado"})
    assert resp.status_code == 200
    assert resp.get_json() == {"id": 99, "nome": "Cliente Simulado"}
