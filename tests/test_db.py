import sqlite3
import pytest

import backend.database as db
from backend.database import guardar_consulta, init_db, obtener_ultimas_consultas


@pytest.fixture
def db_aislada(monkeypatch, tmp_path):
    db_temporal = tmp_path / "test_qsalud.db"
    monkeypatch.setattr(db, "get_connection", lambda: sqlite3.connect(str(db_temporal)))
    init_db()
    return db_temporal


def test_guardar_y_obtener_ultimas_consultas(db_aislada):
    guardar_consulta(
        consulta="Tengo dolor de cabeza leve desde esta mañana y algo de cansancio.",
        resumen="Cefalea leve asociada a posible fatiga o deshidratación.",
        nivel_urgencia="baja",
        recomendacion="Hidratarse bien, descansar en un lugar tranquilo y consultar si persiste más de 48 horas.",
        creado_en="2026-12-03 00:45:00",
    )

    guardar_consulta(
        consulta="Siento opresión fuerte en el pecho y falta de aire hace 15 minutos.",
        resumen="Dolor torácico agudo acompañado de disnea.",
        nivel_urgencia="alta",
        recomendacion="Acudir de inmediato a un servicio de urgencias o llamar a emergencias.",
        creado_en="2026-12-03 00:47:00",
    )

    ultimas = obtener_ultimas_consultas(limite=5)

    assert len(ultimas) == 2
    assert ultimas[0][0] == 2
    assert ultimas[1][0] == 1
    assert any(item[3] == "alta" for item in ultimas)
    assert any(item[3] == "baja" for item in ultimas)