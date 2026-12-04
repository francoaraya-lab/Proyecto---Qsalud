from fastapi.testclient import TestClient

from backend.main import app
from backend.orientation import evaluar_consulta


def test_evaluar_consulta_alta():
    res = evaluar_consulta("Siento opresion fuerte en el pecho y falta de aire")
    assert res["nivel_urgencia"] == "alta"


def test_evaluar_consulta_media():
    res = evaluar_consulta("Tengo fiebre desde ayer")
    assert res["nivel_urgencia"] == "media"


def test_evaluar_consulta_baja():
    res = evaluar_consulta("Me molesta un poco la cabeza al final del dia")
    assert res["nivel_urgencia"] == "baja"


def test_endpoints_post_y_get_consultas():
    client = TestClient(app)

    payload = {"consulta": "Tengo fiebre desde ayer"}
    post_resp = client.post("/consultas", json=payload)
    assert post_resp.status_code in (200, 201)
    assert post_resp.json()["data"]["nivel_urgencia"] == "media"

    get_resp = client.get("/consultas?limite=5")
    assert get_resp.status_code == 200