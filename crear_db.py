import os 
import sqlite3
from config import DATABASE, DATA_DIR

def crear_directorio():
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)

def crear_base_datos():
    crear_directorio()
    conexion = sqlite3.connect(DATABASE)
    cursor = conexion.cursor()


    cursor.execute("""
            CREATE TABLE IF NOT EXISTS espacios(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            codigo TEXT NOT NULL UNIQUE,
            nombre TEXT NOT NULL,
            tipo TEXT NOT NULL,
            capacidad INTEGER NOT NULL,
            ubicacion TEXT,
            estado TEXT NOT NULL
            )
    """)

    conexion.commit()
    conexion.close()

def insertar_datos_pruebas():
    conexion = sqlite3.connect(DATABASE)
    cursor = conexion.cursor()
    cursor.execute("SELECT COUNT(*) FROM espacios")
    cantidad = cursor.fetchone()[0]

    if cantidad == 0:
        espacios = [
            (
                "LAB-01",
                "Laboratorio de compuuto 1",
                "Laboratorio",
                30,
                "Edificios A Nivel 1",
                "DISPONIBLE"
            ),
            (
                "AULA-01",
                "AULA de Computo 101",
                "Examen",
                30,
                "Edificios A Nivel 2",
                "DISPONIBLE"
            ),
            (
                "AULA-02",
                "AULA de Cienca de Datos 101",
                "Laboratorio",
                40,
                "Edificios A Nivel 4",
                "DISPONIBLE"
            )

            
        ]

        cursor.executemany("""
            INSERT INTO espacios(
                codigo,nombre,tipo,capacidad,
                ubicacion,estado
            )
            VALUES(?,?,?,?,?,?)
        """,espacios)

        conexion.commit()
        print("Datos de prueba insertados correctamente")

    else:
        print("La base de datos ya tiene espacios")

    conexion.close()

def main():
    crear_base_datos()
    insertar_datos_pruebas()

    print("base de datos creada correctamente")
    print(f"Ruta de la base de datos: {DATABASE}")

if __name__ == "__main__":
    main()

