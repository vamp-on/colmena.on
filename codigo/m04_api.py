import sqlite3
from contextlib import closing

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

BASE = "temas.db"
app = FastAPI(title="API de repaso")


def consultar(sql, params=()):
    with closing(sqlite3.connect(BASE)) as con:
        con.row_factory = sqlite3.Row
        with con:
            cur = con.execute(sql, params)
            return [dict(f) for f in cur.fetchall()], cur.lastrowid


consultar("CREATE TABLE IF NOT EXISTS temas (id INTEGER PRIMARY KEY, nombre TEXT NOT NULL)")


class TemaNuevo(BaseModel):
    nombre: str = Field(min_length=3, max_length=80)


@app.get("/temas")
def listar():
    filas, _ = consultar("SELECT id, nombre FROM temas ORDER BY id")
    return filas


@app.post("/temas", status_code=201)
def crear(tema: TemaNuevo):
    _, nuevo_id = consultar("INSERT INTO temas (nombre) VALUES (?)", (tema.nombre,))
    return {"id": nuevo_id, "nombre": tema.nombre}


@app.get("/temas/{tema_id}")
def ver(tema_id: int):
    filas, _ = consultar("SELECT id, nombre FROM temas WHERE id = ?", (tema_id,))
    if not filas:
        raise HTTPException(status_code=404, detail="Ese tema no existe")
    return filas[0]
