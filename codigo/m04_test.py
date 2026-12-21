from fastapi.testclient import TestClient

from m04_api import app

cliente = TestClient(app)


def test_crear_y_leer():
    r = cliente.post("/temas", json={"nombre": "Signos vitales"})
    assert r.status_code == 201
    assert cliente.get(f"/temas/{r.json()['id']}").json()["nombre"] == "Signos vitales"


def test_rechaza_nombre_corto():
    assert cliente.post("/temas", json={"nombre": "a"}).status_code == 422


def test_404():
    assert cliente.get("/temas/999999").status_code == 404
