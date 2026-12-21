import sqlite3

# Datos inventados, solo para practicar. Nunca uses datos reales de pacientes.
con = sqlite3.connect("signos.db")
con.row_factory = sqlite3.Row
con.execute("PRAGMA foreign_keys = ON")

con.executescript("""
DROP TABLE IF EXISTS signos;
DROP TABLE IF EXISTS pacientes;
CREATE TABLE pacientes (
  id     INTEGER PRIMARY KEY,
  alias  TEXT NOT NULL UNIQUE
);
CREATE TABLE signos (
  id           INTEGER PRIMARY KEY,
  paciente_id  INTEGER NOT NULL REFERENCES pacientes(id),
  hora         TEXT NOT NULL,
  fc           INTEGER NOT NULL,
  temperatura  REAL NOT NULL
);
""")

with con:  # confirma los cambios al salir del bloque
    con.executemany("INSERT INTO pacientes (alias) VALUES (?)", [("Cama 1",), ("Cama 2",)])
    con.executemany(
        "INSERT INTO signos (paciente_id, hora, fc, temperatura) VALUES (?, ?, ?, ?)",
        [(1, "08:00", 78, 36.6), (1, "12:00", 84, 37.1), (2, "08:00", 96, 38.2)],
    )

consulta = """
SELECT p.alias, COUNT(*) AS tomas, ROUND(AVG(s.fc), 1) AS fc_media, MAX(s.temperatura) AS t_max
FROM signos s
JOIN pacientes p ON p.id = s.paciente_id
GROUP BY p.id
ORDER BY t_max DESC
"""
for fila in con.execute(consulta):
    print(dict(fila))

# Inyección SQL: lo que escribe el usuario nunca se pega dentro del texto SQL.
entrada = "x' OR '1'='1"
mala = f"SELECT alias FROM pacientes WHERE alias = '{entrada}'"
print("Con f-string :", [f["alias"] for f in con.execute(mala)])
buena = "SELECT alias FROM pacientes WHERE alias = ?"
print("Con parámetro:", [f["alias"] for f in con.execute(buena, (entrada,))])
con.close()
