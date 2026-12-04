# Proyecto - Qsalud (Health Orientation Assistant API)

API REST en **FastAPI** para orientación inicial de salud y clasificación de urgencia (`alta`, `media`, `baja`) a partir de consultas de síntomas, con persistencia en **SQLite** y pruebas automatizadas con **pytest**.

> Nota: Esta herramienta ofrece orientación informativa inicial y no reemplaza una evaluación ni diagnóstico médico profesional. Ante síntomas graves o de emergencia, acude de inmediato a un servicio de urgencias.

## Estructura del proyecto

- `backend/main.py`: aplicación FastAPI y endpoints (`POST /consultas`, `GET /consultas`).
- `backend/orientation.py`: lógica de evaluación y clasificación de urgencia (`evaluar_consulta`).
- `backend/database.py`: conexión y operaciones con SQLite (`init_db`, `guardar_consulta`, `obtener_ultimas_consultas`).
- `tests/`: pruebas unitarias y de integración (`test_consultas.py`, `test_db.py`) con aislamiento mediante `tmp_path` y `monkeypatch`.
- `consultas.db`: base de datos SQLite local.

## Instalación y ejecución

1. Activa el entorno virtual en PowerShell:
   ```powershell
   .\.venv\Scripts\Activate.ps1

2. Instalar dependencias:   
    pip install -r requirements.txt

3. Iniciar servidor:
    python -m uvicorn backend.main:app --reload
// Revisa la documentacion interactiva en http://127.0.0.1:8000/docs

4. Pruebas automatizadas
    python -m pytest -v
